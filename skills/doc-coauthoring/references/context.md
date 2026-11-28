# Context Gathering

## The brief

Write this into the document as a short preamble or keep it in the working notes. Six fields, one line each:

```markdown
- Reader: <role, existing knowledge, what they will do after reading>
- Decision / action: <what changes because this document exists>
- Why now: <trigger, deadline, cost of delay>
- Constraints: <length, format, policy, dependencies, non-negotiables>
- Sources: <files, links, data, people>
- Open questions: <what only the user can answer>
```

If the reader field says "everyone" or "leadership", narrow it. A document for everyone is usually read by no one.

## Question bank

Ask only the questions whose answers are not already in the conversation or workspace.

### Any document

1. Who is the primary reader, and what do they already know?
2. What should they decide, approve, build, or do after reading?
3. What is the cost of them getting it wrong?
4. What format and length are fixed by the situation?
5. Which source is authoritative when sources disagree?
6. What must not appear (confidential names, unannounced plans, legal language)?

### Spec / RFC / design doc

- What problem is being solved, and what happens if it is not?
- What are the two or three viable alternatives, and why is this one chosen?
- What is explicitly out of scope?
- Which interfaces, data, or teams does this change?
- How will success be measured after launch?
- What is the rollout and rollback plan?

### Decision record (ADR)

- What decision was made, in one sentence?
- Which options were considered and rejected, and why?
- What would cause this decision to be revisited?
- Who owns the consequences?

### Proposal

- What is being asked for: money, headcount, time, approval?
- What is the ask's smallest viable version?
- What evidence exists today, and what is still a bet?
- What is the deadline, and what happens if it slips?

### Runbook / operational doc

- Who executes this, under what trigger?
- What is the first command, and how do they know it worked?
- What are the stop conditions and escalation path?
- What is the rollback step, and has it been tested?

### Postmortem

- What was the user-visible impact, with duration and scope?
- What was the timeline, in the reader's timezone?
- Which contributing factors were technical, procedural, and organizational?
- Which action items have owners and dates?

## Assumption log

When the user cannot answer, write the assumption inline where it matters:

> `[Assumption: launch is limited to the EU; confirm before publication.]`

Collect the assumptions at the end under **Open assumptions** only if there are more than two. Do not bury a material assumption in a footnote.

## Signals that gathering is done

- You can name the reader's next action without hedging.
- You know which claims need evidence and which are background.
- You can cut at least one section the user initially wanted, for a stated reason.
