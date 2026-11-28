# Skill Audit Rubric

## Scoring model

The scanner starts at 100 and subtracts. Treat the result as a triage order, not a grade on the skill's ideas.

| Area | Weight | What costs points |
|---|---:|---|
| Name and folder | 10 | Invalid name (10), folder does not match `name` (5) |
| Description | 26 | Missing (20), outside 40–400 characters (8), no trigger phrase (6) |
| Entrypoint size | 6 | `SKILL.md` over 500 lines |
| Package size | 13 | Over 400 files (5), over 20 MB (8) |
| Links | 4 per broken link | Relative link target does not exist |
| Portability findings | per finding | See the hazard table |

Grades: **A ≥ 85**, **B ≥ 70**, **C ≥ 55**, **D < 55**.

A D grade usually means the skill was written for a different host, not that its content is bad. `doc-coauthoring` scores 0 while carrying a genuinely useful workflow, because nearly every step names Claude products and tools. That is a porting job, not a rewrite-from-zero job.

## Hazard weights

| Code | Weight | Why it matters |
|---|---:|---|
| `env.claude_skill_dir` | 10 | The variable does not exist in Codex; every script path built from it fails. |
| `host.claude` | 8 | Claude-specific product references make the agent look for menus, connectors, or models that are not there. |
| `path.posix_drive` | 8 | `/d/...` and `cd /d/...` are Git-Bash-only. A native absolute path or workspace-relative path works everywhere. |
| `shell.python3` | 6 | Windows installs commonly expose `python` only. |
| `shell.bashism` | 5 | `pkill`, `sed -i`, `chmod`, and heredocs fail in PowerShell. |
| `path.user_home` | 4 | Another user's home directory is not a portable dependency. |
| `host.webtools` | 4 | `WebSearch` and `WebFetch` are host tool names, not capabilities. |
| `shell.zip` | 3 | `zip` and `unzip` are absent from stock Windows; Python's `zipfile` is universal. |
| `host.product_term` | 3 | "Artifact", "connector", and "project" may map to nothing in the target host. |

The scanner counts every occurrence. One line repeated ten times is one conceptual problem, so read the distinct codes before reacting to the raw score.

## Suppressing intentional examples

A skill that documents bad patterns will trip the same checks as a skill that uses them. Add an `audit_ignore` list to the frontmatter, naming the codes:

```yaml
audit_ignore: [env.claude_skill_dir, host.webtools, shell.bashism]
```

Use this only for text that is quoted as an example and is not executed. Never suppress a code to raise a score.

## What the scanner cannot see

- **Description quality.** Length and trigger words are proxies. A description can pass every check and still attract the wrong requests, or state a capability nobody searches for.
- **Instruction quality.** Whether the skill changes a decision, duplicates what the model already knows, or contains a subtly wrong command.
- **Script correctness.** Run the scripts. A referenced helper that exists but crashes is worse than a broken link, because the link check passes.
- **Permission scope.** Whether the workflow mutates external systems without a stop condition.
- **Duplication across skills.** Two skills with overlapping triggers cause routing ambiguity; audit the set, not only individual files.

## Triage questions

1. Would this skill load on a realistic prompt from a new user? If not, stop: fix discovery first.
2. Does every command run on the user's OS? If not, the skill is a demo, not a tool.
3. Is the large content conditional? If every invocation needs every line, one file is fine. If not, split by mode.
4. Is the third-party pack worth vendoring? A 37 MB, 13,000-file deck workflow should stay upstream with a pinned install command, not be copied into a skills repo.
5. Does the skill still work when a named tool is missing? Prefer capability descriptions with a fallback over hard dependencies.

## Reporting language

State the finding, the consequence, and the fix in one line each. For example:

> `web-access` builds every script path from `${CLAUDE_SKILL_DIR}` (4 occurrences). In Codex the variable is empty, so the dependency check and URL lookup both fail. Fix: resolve the host-provided directory once as `SKILL_DIR`.

Avoid "best practice" advice that does not change behavior. The report is for deciding what to edit next.
