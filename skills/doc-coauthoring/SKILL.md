---
name: doc-coauthoring
description: Co-author a substantial document through context gathering, section-by-section drafting, and a fresh-eyes reader test. Use for specs, design docs, decision records, proposals, PRDs, RFCs, runbooks, postmortems, and other documents where a real reader must understand or act. Not for short replies, copy edits, or documents whose structure the user has already fixed.
license: Apache-2.0
metadata:
  version: "2.0.0"
---

# Doc Co-Authoring

Build the document with the user, not for them. The value is in the questions the user has not answered yet and in the reader test at the end.

## Choose the weight

| Situation | Mode |
|---|---|
| One-page memo, or the user supplied a full outline and draft | **Fast**: write, then run one reader test |
| Multi-section doc, unclear structure, or high-stakes audience | **Full**: all three stages |
| User asks only for polish | Skip this skill; use `humanizer` if installed |

Do not run the full ceremony on a document that already exists in usable form.

## Stage 1 — Gather context

Goal: know the reader, the decision, and the constraints before drafting a line.

1. If the user already dumped context, extract it into a **brief** instead of repeating their words back. Six fields: reader, decision/action, why now, constraints, source material, open questions.
2. Ask only for fields that remain unknown. Prefer one batch of 3–6 numbered questions over a long interview. Say that shorthand answers are fine.
3. If a question can be answered from the workspace, a linked file, or a connected tool, look there first. Do not ask the user to paste what you can read.
4. If the user cannot answer, state the assumption you will write under and mark it in the draft as `[Assumption: …]`. Never silently invent a fact, number, date, or owner.

Use [references/context.md](references/context.md) for the per-document question bank and the brief template.

Exit when you can state the document's one-sentence thesis and the reader's next action.

## Stage 2 — Shape, then draft

### 2a. Agree the skeleton

Propose 3–6 sections, each with a one-line purpose and the reader question it answers. For a doc type with a known shape, start from [references/structures.md](references/structures.md) and cut what does not apply.

Show the skeleton before writing prose. A wrong skeleton wastes more time than a wrong paragraph.

### 2b. Write the scaffold to a real file

Pick a path in the workspace unless the user names one: `docs/<slug>.md` for Markdown, or the user's format (`.docx`, `.pptx`, Google Doc) when they asked for it. Create the file with every heading and a `[To be written]` marker. Never hold the document only in chat.

For Word, PowerPoint, or PDF deliverables, hand off to the matching document skill after the content is settled; do not hand-build OOXML here.

### 2c. One section at a time

For each section, in this order:

1. **Options** — list 5–12 candidate points, including one or two the user has not considered. Keep them short.
2. **Selection** — ask what to keep, cut, merge, or add. Freeform feedback is fine; parse it rather than forcing numbering.
3. **Draft** — write the section into the file. Prefer the user's vocabulary. Lead with the claim, then the support.
4. **Surgical edit** — patch only what the feedback names. Do not reprint the whole document after every change.

Start with the section that carries the most unknowns: the proposal or technical approach, not the summary. Write the summary last.

If three passes produce no substantive change, stop polishing that section and move on.

### 2d. Whole-document pass

After the sections exist, read the file end to end and fix only cross-section problems: contradictions, repeated background, a promise in the intro that no section delivers, a decision that appears after its consequences. Check that every heading earns its place.

## Stage 3 — Reader test

Goal: find what a competent reader cannot understand, not what the author finds elegant.

Run the test on the file, not on your memory of the conversation. Give the test agent the document content only — no chat history, no summary of intent.

If sub-agents are available, run two in parallel and keep their reports separate:

1. **Task reader** — answer 5–8 realistic questions using only the document. Mark each answer found, partial, or absent, and quote the supporting line.
2. **Skeptical reviewer** — list ambiguities, unsupported claims, contradictions, missing owners/dates, and places where the reader must already know something.

Then fix the document, not the test. Re-run only the questions that failed.

If sub-agents are unavailable, produce the question set plus an answer key, then ask the user to test it in a fresh chat or with a colleague. Do not simulate a fresh reader in the same context and call it a test.

Use [references/reader-test.md](references/reader-test.md) for prompts, the scoring rubric, and the fallback procedure.

## Codex mechanics

- **Match the user's language.** Write the document in the language the reader will read, even if the conversation is in another.
- **Files over chat.** The document lives in the workspace; chat carries decisions and diffs. When you edit, say which section changed, not "I updated the doc".
- **Preserve the user's edits.** If the user edited the file, re-read it before patching. Never overwrite their changes with your earlier draft.
- **One canonical file.** Do not create `doc-v2-final.md`. Keep one path and let version control hold history.
- **Cite what you used.** Link source files and URLs inline where the claim appears, not in a bibliography the reader has to reconcile.
- **Stop at the reader test.** A document that passes is done; do not keep rewriting because more edits are possible.

## Done when

- The thesis is stated in the first screen of the document.
- Every section answers a question the reader actually has.
- No claim, number, owner, or date is unsupported or invented.
- The task reader can answer the core questions from the document alone.
- The user has the file path and a short list of what changed in the final pass.

> Adapted from Anthropic's `doc-coauthoring` skill (Apache-2.0). See the repository `NOTICE.md` for attribution and the list of changes.
