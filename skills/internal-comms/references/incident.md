# Incident / Outage Notice

**Audience:** affected users and support staff. **Length:** short, updated on a fixed cadence.

## Structure

1. **Impact** — what is broken, for whom, since when.
2. **Current status** — investigating / mitigating / monitoring / resolved.
3. **What we know** — confirmed facts only.
4. **What you should do** — workaround, or "no action needed".
5. **Next update** — an absolute time, not "soon".

## Rules

- Impact first. Readers do not need the architecture before they know whether they are affected.
- Never speculate about cause in the first notice. "We are investigating" is a complete status.
- Give a workaround if one exists, even if temporary.
- Put the next update time in every notice, including the resolved one.
- Do not blame a vendor, a team, or a person. Name the failed component.
- Once resolved, publish a short timeline and the follow-up owner.

## Example

```text
**Checkout errors — investigating**
Impact: Card payments are failing for about 15% of checkout attempts since 14:05 CST.
Status: Investigating. Read traffic is healthy; the failure is in the payment provider callback.
What to do: Retry after 15 minutes. Orders are not being lost; failed attempts are not charged.
Next update: 15:10 CST, or sooner if the status changes.
```

## Common failures

- "We are aware of an issue" with no scope.
- A cause stated before it is confirmed.
- No next-update time, so users refresh for hours.
- The resolved notice omits the workaround or the follow-up.
