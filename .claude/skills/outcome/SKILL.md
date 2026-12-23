---
name: outcome
description: Record what happened to the user's job applications (interview invitations, stages, offers, rejections, silence), draft follow-up and thank-you notes for them to send, and sweep stale applications. Use when the user reports news about an application, asks which applications have gone quiet, or asks for a follow-up message.
---

# Outcomes and follow-ups

Adapted from the `/outcome` command of the open-source ai-job-search project, for the tracker in `notes/applications-tracker.md` (section "Responses, interviews and follow-ups").

## Status words

`applied`, `interview`, `offer`, `hired`, `rejected`, `no_response`, `withdrawn`. Final: the last four. Offers the user fills in themselves start as "CV ready" and become "Applied" when they confirm it.

## Record news

1. Match the company (and role) in the offers table. Several matches: ask which. None: ask for company, role, date applied and channel, and add a row.
2. Add a dated line to the responses table and update the row's status. Keep feedback in the user's own words.
3. When an interview stage is recorded, offer a thank-you note and the `interview` skill.
4. After three or more final outcomes, suggest a calibration pass: compare which kinds of offers got interviews against the fit scores in their `offer.md` files, and propose (not apply) changes to the rubric in the `job-check` skill.

## Follow-ups (`outcome followup [days]`)

- Candidates: status `applied` or `interview`, quiet for 10 days or more (or the number the user gives), and fewer than two follow-ups logged.
- Show them as a table (company, role, days quiet, follow-ups sent, channel, contact) and draft only for the ones the user picks.
- Draft 60 to 120 words in the language and register of the letter sent: the role by name, one fact already in the CV or letter, a polite question about the timeline. `notes/writing-style.md` applies.
- **Draft only. The user sends it.** When they confirm, log "followed up YYYY-MM-DD" in the row's notes and save the text as `followup_YYYY-MM-DD.md` in the offer folder. Never offer a third follow-up.

## Stale sweep (`outcome stale [days]`)

Open applications with no reply for 60 days or more (or the number the user gives): list them and propose `no_response`. Change nothing until the user answers "all", a selection, or "skip".
