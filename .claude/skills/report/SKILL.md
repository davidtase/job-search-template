---
name: report
description: Build a dashboard of the user's job-application pipeline from notes/applications-tracker.md - applications per day, per site and per track, skipped offers and their reasons, pending items, and the responses and follow-ups due. Use when the user asks for a summary, a dashboard or "how is the search going".
---

# Pipeline report

Adapted from the `/html-report` command of the open-source ai-job-search project.

1. Run `python3 tools/tracker_stats.py` (JSON: every offers-table row classified as applied / needs_user / skipped, plus counts per site, track and day). Read the "Needs user" section and the responses table of the tracker yourself.
2. Compute, without guessing:
   - applications per day, per site and per track (the role folders);
   - offers read vs applied (rows titled "Other ... results" are batches of several skipped ads: count them as batches);
   - the most frequent skip reasons, grouped from the Notes column;
   - open items for the user, and applications quiet for 10 days or more.
3. Write a self-contained `notes/report.html` (inline SVG, no external scripts) with the numbers above, one chart per breakdown and a filterable table of applications. Data only from the tracker; no contact details on the page. Do not commit it or publish it unless the user asks.
