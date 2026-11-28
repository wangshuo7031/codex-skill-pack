---
name: skill-audit
description: Audit one or more Codex skills for discovery quality, host portability, broken links, and context cost. Use when the user asks why a skill is not triggering, whether a skill is safe to share, to review or clean up their skills folder, or to make a Claude Code skill work in Codex.
license: MIT
metadata:
  version: "1.1.0"
audit_ignore:
  - host.claude
  - env.claude_skill_dir
  - shell.python3
  - shell.bashism
  - shell.zip
  - path.posix_drive
  - path.user_home
  - host.webtools
  - host.product_term
---

# Skill Audit

Report first. Fix only what the user asks to fix, or when they asked for an audit-and-repair pass.

## Run the scan

Resolve the absolute directory containing this `SKILL.md` as `SKILL_DIR`. Do not assume the CWD.

```bash
python "${SKILL_DIR}/scripts/audit_skills.py" "<skills-dir>" --json
```

- `<skills-dir>` defaults to `~/.codex/skills` when omitted.
- Pass several roots to compare installed packs.
- `--threshold 70` makes the command exit nonzero when any skill scores below the bar; use it in CI, not for a first look.
- Use `--json` when you need per-line findings; use the default table for a human summary.

On Windows, if `python` is the only launcher, use it. Never invent a third path.

## Interpret before editing

Read [references/rubric.md](references/rubric.md) before assigning severity. The score is a triage aid, not a verdict: a 70-point skill with one broken discovery description matters more than a 95-point skill with four cosmetic hits.

If a skill deliberately quotes an anti-pattern as an example, declare the finding codes under `audit_ignore` in its frontmatter instead of deleting the example. This skill does that itself: its fix table names `pkill`, `${CLAUDE_SKILL_DIR}`, and `WebSearch` on purpose.

Order of repair:

1. **Discovery** — `name`, folder match, and a description that states both capability and trigger. A skill that never loads has no other quality.
2. **Correctness** — broken links, missing scripts, commands that cannot run on the host OS, paths that only exist on the author's machine.
3. **Host fit** — Claude-only vocabulary, environment variables, tool names, or product features that Codex does not provide.
4. **Context cost** — a 1,000-line entrypoint that should route into references; a 30 MB asset tree that should stay upstream.
5. **Prose** — duplicated rules, generic advice, examples that do not change a decision.

## Report format

Give the user:

- a table of `skill | score | grade | decisive findings`
- for each C/D skill, the single change that would raise it the most
- for each A skill, whether it should be left alone
- a clear split between **fix now**, **fix later**, and **do not vendor** (machine-specific or oversized third-party packs)

Do not rewrite descriptions into marketing copy. The description is a routing signal: capability + when to use + a boundary when misrouting is likely.

## Fix patterns that recur

| Finding | Fix |
|---|---|
| `${CLAUDE_SKILL_DIR}` or `${CLAUDE_PLUGIN_ROOT}` | Resolve the directory containing `SKILL.md` from the host-provided path; name it `SKILL_DIR` once and reuse it. |
| `python3` | Document `python` as the Windows fallback, or call `sys.executable` from a wrapper. |
| `pkill`, `sed -i`, `chmod`, `zip`, `unzip` | Ship a Python or Node helper; keep the shell one-liner only as a POSIX convenience. |
| `Claude`, `claude.ai`, "artifacts", "connectors" | Rewrite as host-neutral actions: write a file, read a URL, call the available MCP tool. |
| `WebSearch` / `WebFetch` as required tools | Describe the capability ("search the web", "fetch a URL") and let the host choose. |
| Absolute home paths | Use the host-provided skill directory, a workspace-relative path, or an environment variable. |
| Decorative `README.md` inside a skill | Remove it; `SKILL.md` is the entrypoint. Keep repo-level docs outside the skill folder. |

## Verify the repair

Re-run the scan. A repair counts only when the score moves for the intended reason and the skill still triggers on a realistic prompt. Read the changed description aloud as a routing sentence: "Use this when…". If it does not name a concrete task, it is not done.
