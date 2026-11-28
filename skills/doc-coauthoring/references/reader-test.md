# Reader Test

## Principle

The test measures the document, not the author. Give the test reader the document and a task. Never give it the conversation, the outline, or a summary of what you meant. If it needs context that is not in the file, that is a finding.

## Task reader

Generate 5–8 questions a real reader would ask while trying to use the document. Mix discovery questions ("Is this relevant to me?"), comprehension questions ("What exactly changes?"), and action questions ("What do I do next?").

Spawn one agent with this prompt shape:

```text
You are a reader of the document below. You have no other context.
Answer each question using only the document.
For each answer, return:
- verdict: found | partial | absent
- answer: one or two sentences
- evidence: the exact heading or sentence you used, or "none"

Questions:
1. ...
2. ...

Document:
<full text>
```

Score: `found` = 1, `partial` = 0.5, `absent` = 0.

- **Pass**: at least 80% of the total, with no `absent` on an action question.
- **Revise**: any action question absent, or two or more comprehension questions partial/absent.
- **Rewrite section**: the core decision question is absent.

## Skeptical reviewer

Spawn a second agent with a different job, so it does not simply repeat the first:

```text
You are reviewing this document as a skeptical stakeholder who must approve or act on it.
List only concrete problems, each with the quoted line:
- ambiguous scope or ownership
- claims without evidence
- contradictions between sections
- missing dates, owners, metrics, or rollback
- background the intended reader already has
- anything that requires knowledge not in the document

Do not rewrite the document. Maximum 10 findings, strongest first.
<full text>
```

Triage its findings: factual gap, structural gap, or style. Fix factual and structural gaps; leave style to `humanizer`.

## Consolidated report

Return this to the user:

```markdown
## Reader test
- Questions passed: 6/8
- Blocking gaps: 2
- Non-blocking gaps: 3

### Blocking
1. <question> — <why the document fails> — <section to fix>

### Non-blocking
...
```

Fix the document, then re-run only the failed questions. Re-running everything invites overfitting to the test.

## Fallback without sub-agents

1. Write the question set and an answer key into `docs/<slug>-reader-test.md`.
2. Ask the user to open a fresh chat, paste only the document, and ask the questions.
3. Have them paste the answers back. You score and fix.
4. If the user cannot test, say the document is "drafted, reader test pending" rather than claiming it is validated.

## Anti-patterns

- **Testing with context.** A reader that knows the plan will fill every gap. Start clean.
- **Leading questions.** "How does the rollout work?" beats "Don't you think the rollout section is clear?"
- **Fixing the test.** If a question is genuinely out of scope, remove the question and say why; do not keep it and accept a wrong answer.
- **Infinite loops.** One fix pass and one re-test. If it still fails, the section needs a rewrite, not another edit.
