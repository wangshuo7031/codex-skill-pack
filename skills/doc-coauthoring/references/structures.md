# Document Structures

Use these as starting shapes, not compliance checklists. Every section must answer a reader question; delete the rest.

## Spec / RFC / design doc

| Section | Reader question |
|---|---|
| Summary | What is being proposed, in five lines? |
| Problem / context | Why is the status quo insufficient? |
| Goals and non-goals | What is in scope, and what is deliberately excluded? |
| Proposal | How does it work? |
| Alternatives | What else was considered, and why not? |
| Interfaces and data | What changes for other systems or teams? |
| Rollout | How does it ship, and how is it reversed? |
| Risks | What could fail, and what is the mitigation? |
| Open questions | What is still undecided, and who decides? |

Common failures: a proposal that never states the trade-off; "non-goals" used to hide a missing requirement; rollout described as "deploy".

## Decision record (ADR)

1. **Status** — proposed / accepted / superseded, with date.
2. **Context** — the forces that made a decision necessary.
3. **Decision** — one sentence, active voice.
4. **Consequences** — what gets easier, what gets harder, what is now forbidden.
5. **Alternatives** — each with the reason it lost.
6. **Revisit if** — the condition that would reopen the decision.

Keep it under one page. An ADR that needs a table of contents is a design doc.

## PRD

| Section | Reader question |
|---|---|
| Problem | Whose problem, how often, how painful? |
| Users and jobs | Who is this for, and what are they trying to finish? |
| Success metrics | What number moves, from what to what, by when? |
| Requirements | What must the product do? Rank must / should / won't. |
| UX flow | What does the user see and do, step by step? |
| Edge cases | What happens at empty, error, permission denied, and scale? |
| Dependencies | What must other teams ship first? |
| Launch | What is the rollout, support plan, and kill switch? |

Common failures: a feature list with no user job; metrics with no baseline; no "won't" list, so scope grows silently.

## Proposal / business case

1. **Ask** — the decision and the amount, in the first paragraph.
2. **Why now** — the trigger and the cost of delay.
3. **Evidence** — what is known, with sources; separate facts from projections.
4. **Plan** — phases, owners, and the first milestone.
5. **Return** — expected outcome, measured how, sensitivity to the main assumption.
6. **Risks** — what would make this fail, and the mitigation.
7. **Appendix** — detail that supports the case without interrupting it.

Lead with the ask. A proposal that builds suspense loses the reader before the number.

## Runbook

- **Trigger** — the alert or condition that starts this runbook.
- **Preconditions** — access, tools, and state required.
- **Steps** — numbered commands with the expected output after each.
- **Verification** — how to prove the system is healthy.
- **Rollback** — the exact reversal, with its own verification.
- **Escalation** — who to call, when, and with what information.
- **Post-incident** — what to record and where.

Write commands so they can be pasted. Never write "restart the service" without the command and the success signal.

## Postmortem

1. **Impact** — who was affected, for how long, how severely.
2. **Timeline** — detected, mitigated, resolved; use absolute timestamps with timezone.
3. **Root causes** — technical and procedural, without blaming individuals.
4. **What went well** — the detection or response that worked.
5. **Action items** — owner, date, and the check that proves completion.

Blameless does not mean causeless. Name the missing guardrail, not the person who tripped.

## One-page memo

1. **Bottom line** — the recommendation, up front.
2. **Three reasons** — each one sentence with its evidence.
3. **What it costs** — money, time, people, risk.
4. **What happens next** — the decision needed and by when.

One page means one page. If it spills, the bottom line is doing too little work.
