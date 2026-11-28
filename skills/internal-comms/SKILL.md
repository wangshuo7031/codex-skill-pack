---
name: internal-comms
description: Draft internal communications for a company or team, including 3P updates, status reports, leadership updates, newsletters, FAQs, incident notices, launch announcements, and general staff emails. Use when the user asks to write or improve an internal update, announcement, or company-wide message. Not for external marketing, press releases, or customer support replies.
license: Apache-2.0
metadata:
  version: "2.0.0"
---

# Internal Communications

An internal message competes with fifty others in the same inbox. Its job is to make one thing clear and one action easy.

## Before writing

Establish four facts. If the user supplied them, do not ask again.

1. **Audience** — who reads this, and what do they already know?
2. **One action** — what should they do, decide, or stop doing after reading?
3. **Channel** — email, Slack/Teams post, all-hands note, or intranet. Each has a different length and greeting.
4. **Deadline or date** — when this matters, in the reader's timezone.

If the user gives only a topic, draft the most likely version and mark the assumptions at the bottom. Do not open with a questionnaire when a usable draft is possible.

## The quality bar

- **Lead with the news.** The first sentence contains the change, not the background.
- **Name the actor.** "Finance will close the books on the 5th" beats "the books will be closed".
- **Quantify.** Dates, numbers, percentages, headcount, cost. If a number is unknown, write "TBD by <owner>" rather than a vague adjective.
- **One ask per message.** If there are three asks, rank them and say which is first.
- **Skimmable in 30 seconds.** Subject line, headline, then bullets. A reader who stops after the first screen should still know what changed.
- **No throat-clearing.** Delete "I hope this finds you well", "as you may know", "in today's fast-moving environment", and "we are excited to announce" unless the excitement is itself the news.
- **Match the company voice.** Formal or direct, Chinese or English — follow the user's sample. When there is no sample, prefer plain and specific.

## Route by type

| Request | Read |
|---|---|
| Weekly Progress / Plans / Problems | [references/3p-update.md](references/3p-update.md) |
| Project or status report | [references/status-report.md](references/status-report.md) |
| Leadership update / all-hands note | [references/leadership-update.md](references/leadership-update.md) |
| Company newsletter | [references/newsletter.md](references/newsletter.md) |
| FAQ / repeated questions | [references/faq.md](references/faq.md) |
| Incident or outage notice | [references/incident.md](references/incident.md) |
| Launch / policy change / announcement | [references/announcement.md](references/announcement.md) |
| Anything else | [references/general.md](references/general.md) |

Read one reference, not the whole set. If the request straddles two types, choose the one matching the reader's decision and borrow only the format from the other.

## Drafting order

1. Write the subject line and first sentence first. If they do not carry the news, the rest will not fix it.
2. Add the minimum context needed to understand the change.
3. Add the action, owner, and date.
4. Cut every sentence that only restates importance.
5. Check names, figures, links, and dates against the source. Mark anything you could not verify.

## Final check

- Could a reader who stops after one sentence still act correctly?
- Is there exactly one primary ask?
- Does every bullet contain a fact rather than a category?
- Are all dates absolute ("Nov 28") rather than relative ("next Friday")?
- Is confidential or unannounced information excluded?

If the draft still reads like a press release, run `humanizer` on it before sending.

> Adapted from Anthropic's `internal-comms` skill (Apache-2.0). See the repository `NOTICE.md` for attribution and the list of changes.
