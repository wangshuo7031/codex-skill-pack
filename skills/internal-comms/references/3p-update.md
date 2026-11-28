# 3P Update (Progress, Plans, Problems)

**Audience:** manager, skip-level, or adjacent teams. **Length:** under 60 seconds to read.

## Format

```text
[emoji] <Team> — <date range>
Progress: <1–3 sentences>
Plans: <1–3 sentences>
Problems: <1–3 sentences, each with the help needed>
```

- **Progress** — shipped, launched, closed, or measurably moved. Not "worked on".
- **Plans** — the next period's top 1–3 priorities, not the full backlog.
- **Problems** — blockers with owner and ask. "Design review is stuck on X; need Y by Thursday" beats "design is challenging".

## Rules

- One line per section. If it needs a paragraph, it is a status report, not a 3P.
- Numbers where they exist: "shipped 3 of 5", "cut p95 latency 820→410 ms".
- The same problem appearing three weeks running is an escalation, not a status. Say what decision you need.
- No preamble, no closing thanks. The format is the message.

## Example

```text
🛠 Payments — Nov 21–27
Progress: Shipped refund API to 100% of merchants; cut checkout p95 from 820 to 410 ms.
Plans: Finish chargeback retry job; start PCI evidence collection for the Q1 audit.
Problems: Legal review of the new merchant agreement is 6 days overdue. Need Priya to approve by Wed or the Dec 4 launch slips.
```

## Common failures

- Progress listed as activity ("had meetings", "aligned with X").
- Plans that are a wish list rather than a commitment.
- Problems with no ask, so leadership cannot help.
- A different format every week, which makes the set unskimmable.
