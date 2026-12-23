---
name: interview
description: Prepare the user for a scheduled interview on one of their tracked applications - a stage-specific prep pack built from the CV and letter actually sent, verified company research, STAR answers from the fact bank, honest bridges for the gaps, questions to ask, and an optional mock interview. Use when the user mentions an interview, a call from a recruiter, or asks to practise.
---

# Interview preparation

Adapted from the `/interview` command of the open-source ai-job-search project. The content (STAR examples, hard questions, questions to ask) is in `notes/interview-prep.md`; this skill is the procedure.

1. **Find the application** in `notes/applications-tracker.md`. If it is not there, ask for the company, role and posting, and add a row.
2. **Load what the interviewer read:** the offer folder's `offer.md`, `CV.pdf` (`pdftotext -layout`), and `cover_letter.md` or `Cover_Letter.pdf`. Also read any earlier `interview_prep_*.md` and the tracker's response lines for this company.
3. **Ask the user** (only what is not recorded): stage, date, format, interviewer names and roles.
4. **Research the company** from its own website, found by searching its name. Two or three recent, checkable facts, each checked on its source page.
5. **Interviewer:** only when the user gives a name or a profile URL, and only professional information (role, earlier employers, education, languages). Leave out photos, personal posts, family, age and location. Keep it to a short "Who you are talking to" section.
6. **Build the pack** and save it as `interview_prep_<stage>.md` in the offer folder:
   - Likely questions: the gaps in `offer.md` first, then each requirement, then the stage.
   - STAR mapping from `notes/interview-prep.md`. For a question no example covers, draft one from fact-bank facts only and offer to add it.
   - Consistency brief: the claims and numbers on the CV and letter most likely to be probed.
   - Hard questions with the confirmed answers; anything marked **[ask]** is asked before the interview, never invented.
   - 4-6 questions to ask, minus those the company website already answers.
7. **Offer a mock interview** following the protocol in `notes/interview-prep.md`.
8. **Close:** remind the user to report the outcome; record it with the `outcome` skill and offer a thank-you note.

If the user states a new fact during preparation, ask whether it can go into the fact bank, and add it there when they agree.
