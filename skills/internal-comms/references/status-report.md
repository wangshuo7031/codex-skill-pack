# Status Report

**Audience:** sponsor, steering group, or cross-functional partners. **Length:** one screen.

## Structure

1. **Status** — Green / Amber / Red, one sentence of justification.
2. **Since last report** — 3–5 completed items with dates or evidence.
3. **Next period** — 3–5 committed items with owners.
4. **Risks and issues** — each with impact, owner, and mitigation.
5. **Decisions needed** — the decision, the options, the deadline, the recommender.
6. **Metrics** — only the measures that changed or are off track.

## Rules

- Status color is about the goal, not effort. Amber means "the date or scope is at risk", not "we are busy".
- Every risk has an owner. An ownerless risk is a surprise waiting to happen.
- Separate facts from forecasts: "migration is 60% complete" vs "we expect to finish next week".
- If nothing changed, say so in one line. Do not pad the report to look active.

## Example

```text
Status: AMBER — on scope, but the Dec 12 date depends on the data migration.

Since last report
- Migrated 8 of 12 tenant schemas (Nov 24).
- Cut over read traffic for the first 2 tenants; zero Sev-1s (Nov 26).

Next period
- Migrate remaining 4 schemas — owner: Wei, by Dec 3.
- Run rollback drill — owner: An, by Dec 5.

Risks
- Tenant 11 has 400 GB of legacy blobs; transfer window may exceed 6 h.
  Owner: Wei. Mitigation: pre-copy 80% this week, delta on cutover night.

Decisions needed
- Approve a 2-hour maintenance window on Dec 11 (options: Dec 11 02:00–04:00 or Dec 18).
  Recommend Dec 11. Decision by Dec 1, or the date moves a week.
```

## Common failures

- A green status with an unmentioned dependency.
- "In progress" repeated for three reports with no delta.
- Decisions listed without a deadline, so no one decides.
