#!/usr/bin/env python3
"""Audit Codex skills for discovery quality, portability, and structure.

Usage:
    python audit_skills.py [SKILLS_DIR ...] [--json] [--threshold 70]

Exit code 0 always unless a path is missing; this is a report, not a gate.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - frontmatter parser still works
    yaml = None

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"```.*?```", re.S)

HAZARDS = [
    ("host.claude", re.compile(r"\bClaude\b|claude\.ai|\bClaude Code\b", re.I), 8,
     "Claude-specific product or model reference; rephrase for Codex."),
    ("env.claude_skill_dir", re.compile(r"\$\{?CLAUDE_[A-Z_]+\}?"), 10,
     "Claude-only environment variable; use the absolute directory containing SKILL.md."),
    ("shell.python3", re.compile(r"(?<![\w.-])python3(?![\w.-])"), 6,
     "`python3` may not exist on Windows; document `python` fallback."),
    ("shell.bashism", re.compile(r"\bpkill\b|\bchmod\b|\bsed -i\b|/bin/(?:ba)?sh|<<\s*'?EOF'?"), 5,
     "POSIX-only shell construct; provide a PowerShell equivalent or a Python helper."),
    ("shell.zip", re.compile(r"(?<![\w-])(?:unzip|zip)\s+-?[A-Za-z]"), 3,
     "`zip`/`unzip` may be absent on Windows; prefer Python zipfile."),
    ("path.posix_drive", re.compile(r"(?<![\w:])/d/|cd\s+/[a-z]/", re.I), 8,
     "MSYS/Git-Bash drive path; use a native absolute path."),
    ("path.user_home", re.compile(r"[A-Za-z]:\\\\Users\\\\[^\\\s]+|/home/[^/\s]+"), 4,
     "Hardcoded user path; use an environment variable or relative path."),
    ("host.webtools", re.compile(r"\b(?:WebSearch|WebFetch)\b"), 4,
     "Host-specific web tool names; describe the capability, not the tool."),
]

PRODUCT_TERMS = re.compile(r"\b(?:Claude app|Claude\.ai|create_file)\b", re.I)


@dataclass
class Finding:
    code: str
    line: int
    weight: int
    message: str
    excerpt: str


@dataclass
class Report:
    path: str
    name: str = ""
    folder_match: bool = False
    description: str = ""
    description_len: int = 0
    skill_md_lines: int = 0
    files: int = 0
    size_kb: int = 0
    broken_links: list[str] = field(default_factory=list)
    findings: list[Finding] = field(default_factory=list)
    score: int = 0
    grade: str = ""


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    raw = parts[1]
    if yaml is not None:
        try:
            data = yaml.safe_load(raw)
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    meta = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return meta


def strip_code(text: str) -> str:
    return FENCE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def iter_lines(text: str):
    in_fence = False
    for no, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        yield no, line, in_fence


def check_links(skill_dir: Path, text: str) -> list[str]:
    broken = []
    for m in LINK_RE.finditer(text):
        target = m.group(1).split("#", 1)[0]
        if not target or "://" in target or target.startswith(("mailto:", "tel:", "/")):
            continue
        target = target.replace("%20", " ")
        if not (skill_dir / target).exists():
            broken.append(target)
    return sorted(set(broken))


def audit(skill_md: Path) -> Report:
    skill_dir = skill_md.parent
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    meta = parse_frontmatter(text)
    rep = Report(path=str(skill_dir))
    rep.name = str(meta.get("name") or skill_dir.name)
    rep.folder_match = rep.name == skill_dir.name
    rep.description = " ".join(str(meta.get("description") or "").split())
    rep.description_len = len(rep.description)
    rep.skill_md_lines = len(text.splitlines())

    for f in skill_dir.rglob("*"):
        if f.is_file() and "__pycache__" not in f.parts:
            rep.files += 1
            rep.size_kb += f.stat().st_size // 1024

    # Broken relative links only in the entrypoint and first-level references.
    rep.broken_links = check_links(skill_dir, text)

    for no, line, in_fence in iter_lines(text):
        for code, pattern, weight, message in HAZARDS:
            if pattern.search(line):
                rep.findings.append(Finding(
                    code=code, line=no, weight=weight, message=message,
                    excerpt=line.strip()[:160],
                ))
        if PRODUCT_TERMS.search(line):
            rep.findings.append(Finding(
                code="host.product_term", line=no, weight=3,
                message="Claude-product vocabulary; rewrite as host-neutral steps.",
                excerpt=line.strip()[:160],
            ))

    ignore = meta.get("audit_ignore") or meta.get("audit-ignore") or []
    if isinstance(ignore, str):
        ignore = [ignore]
    ignore = {str(code) for code in ignore}
    if ignore:
        rep.findings = [f for f in rep.findings if f.code not in ignore]

    score = 100
    if not NAME_RE.match(rep.name):
        score -= 10
    if not rep.folder_match:
        score -= 5
    if not rep.description:
        score -= 20
    elif not (40 <= rep.description_len <= 400):
        score -= 8
    elif not re.search(r"\b(?:use when|use this|use for|when the user|trigger|适用|用于)\b", rep.description, re.I):
        score -= 6
    if rep.skill_md_lines > 500:
        score -= 6
    if rep.files > 400:
        score -= 5
    if rep.size_kb > 20_000:
        score -= 8
    score -= 4 * len(rep.broken_links)
    score -= sum(f.weight for f in rep.findings)
    rep.score = max(0, min(100, score))
    rep.grade = "A" if rep.score >= 85 else "B" if rep.score >= 70 else "C" if rep.score >= 55 else "D"
    return rep


def find_skills(root: Path) -> list[Path]:
    if (root / "SKILL.md").is_file():
        return [root / "SKILL.md"]
    found = []
    for p in root.rglob("SKILL.md"):
        if ".system" in p.parts or "node_modules" in p.parts:
            continue
        found.append(p)
    return sorted(found)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="*", default=[str(Path.home() / ".codex" / "skills")])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--threshold", type=int, default=0, help="exit 1 if any score is below this")
    args = ap.parse_args()

    reports = []
    for raw in args.roots:
        root = Path(raw).expanduser()
        if not root.exists():
            print(f"missing: {root}", file=sys.stderr)
            return 2
        for skill_md in find_skills(root):
            reports.append(audit(skill_md))
    reports.sort(key=lambda r: (-r.score, r.name))

    if args.json:
        print(json.dumps([asdict(r) for r in reports], ensure_ascii=False, indent=2))
    else:
        print("| Skill | Score | Grade | Lines | Files | KB | Top findings |")
        print("|---|---:|---|---:|---:|---:|---|")
        for r in reports:
            codes = sorted({f.code for f in r.findings})
            extras = []
            if r.broken_links:
                extras.append(f"broken links: {', '.join(r.broken_links[:3])}")
            top = ", ".join(codes[:4] + extras) or "-"
            print(f"| {r.name} | {r.score} | {r.grade} | {r.skill_md_lines} | {r.files} | {r.size_kb} | {top} |")
        lows = [r for r in reports if r.score < args.threshold]
        if lows:
            print(f"\n{len(lows)} skill(s) below threshold {args.threshold}.", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
