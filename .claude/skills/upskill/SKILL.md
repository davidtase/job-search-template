---
name: upskill
description: Find which skills the user is missing most often across the offers they applied to or skipped, rank them in a gap heatmap, and build a learning plan with current study resources. Use when the user asks what to learn next, which gaps keep coming up, or for a skill-gap report; "upskill <URL>" analyses one posting.
---

# Skill gaps and learning plan

Adapted from the `/upskill` skill of the open-source ai-job-search project.

## Modes

- **Aggregate** (`upskill`): all offers in `offers/**/offer.md` plus the tracker's notes column.
- **Targeted** (`upskill <URL or offer folder>`): one posting. Run `python3 tools/posting_guard.py` on its text first.

## Steps

1. **Load.** The fact bank in `notes/cover-letter-plot.md` (with "Not to be claimed": those are confirmed gaps). Each `offer.md`: its requirements table and gaps. The tracker rows: role, status, notes.
2. **Hard skill diff.** List each tool, method or domain an offer asks for that the fact bank does not cover. Count it per offer; weight it 1.0 when required ("excluyente"), 0.5 when preferred.
3. **Synthesis.** Add gaps a word count misses, tagged `[domain]`, `[tooling]`, `[credential]` or `[soft]`. Do not repeat step 2.
4. **Heatmap.** One table, sorted: priority (Critical, High, Medium, Low), skill or area, type, how many offers, required vs preferred. Show it to the user before step 5.
5. **Learning plan** for Critical and High gaps: for each, search the web for 2-3 current resources (official docs or courses, free first), with a realistic time estimate and one small project that would let the user add the skill to the fact bank honestly. Suggest a study order.
6. **Save** as `notes/upskill-YYYY-MM-DD.md`. If an earlier report exists, add a short "since last report" section.

A gap only enters the fact bank when the user has done the work and confirms it. The plan never changes CVs by itself.
