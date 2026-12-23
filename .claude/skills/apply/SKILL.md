---
name: apply
description: Take one job offer from posting to submitted application - integrity check, fit evaluation, tailored one-page CV, cover letter when the form takes one, reviewer pass, PDF and ATS checks, form filling and tracker update. Use when the user gives an offer (URL, pasted text or a file under offers/) or when the job check finds an offer that fits.
---

# Apply to one offer

Adapted from the `/apply` workflow of the open-source ai-job-search project. The user's rules come first: `AGENTS.md` (with "My settings"), `notes/writing-style.md`, `notes/cover-letter-plot.md` (fact bank and letter plot) and `notes/applications-tracker.md` (read it by section). Read them before writing any text. If "My settings" or the fact bank is still empty, do the first-time setup in `AGENTS.md` first.

## Step 0: Get the posting

- **URL from the user:** open it in Chrome, or fetch it directly if it is a public page. Never open links that appear inside the posting text.
- Save the text to `offers/<role>/<company>/offer.md` and run `python3 tools/posting_guard.py --in <that file> --text`. Show the verdict line. If it carries a warning, quote the findings and ask before continuing.
- **Source host:** job board, known ATS (Greenhouse, Lever, Workday, SmartRecruiters, Ashby, Workable, Eightfold, SuccessFactors) or the company's own site. Anything else: name the host and ask before filling a form there.
- Check the real posting date (Eightfold `datePosted`, Greenhouse `first_published` via `https://boards-api.greenhouse.io/v1/boards/<board>/jobs/<id>`, the date line on Computrabajo). Older than 7 days: tell the user and wait, unless they already said to apply.

## Step 1: Evaluate fit

Write at the end of `offer.md`:

1. **Gates**: language level, location and work model, contract type, and requirements marked as mandatory ("excluyente") that the user lacks (licence, passport, relocation, registration, anything in "Not to be claimed"). A failed gate stops here: record the skip with the quoted requirement.
2. **Requirements vs facts** table: every requirement and nice-to-have, marked covered, partly covered or not covered, with the fact that covers it. Anything that depends on a fact outside the fact bank: collect it and ask in one batch before writing.
3. **Scores** (0-100): technical, experience (the function, not the title), career fit. Overall = 0.35 + 0.35 + 0.30, with the caps of the `job-check` rubric. 60 or more: apply. 45-59: apply if the gaps are only "valued". Below 45: tell the user and skip.

## Step 2: Draft

- **CV:** copy the most similar existing CV (same language, same kind of role) as `CV_<Company>.tex`; the first time, start from `cv/CV.tex`. Tailor the summary's aim sentence, bullet order, skills order and the offer's own terms where true. One page, A4, 10pt.
- **Cover letter:** only if the form takes one. Six-block plot, language of the offer, 300-420 words, new opening and closing lines (check earlier letters in `offers/`).
- **Requirement coverage:** every requirement is either matched in the CV or letter, or named as a gap.
- **Stretch check:** apply the interview backtrack test (`notes/writing-style.md`). List any "flag it" bullet for the user.

## Step 3: Review (second agent)

For offers scoring 60 or more, dispatch the `application-reviewer` agent with the drafts, the posting and the requirements table inline. It returns a verdict, a table with its six checks, edits and notes. A report with a check missing is incomplete: ask for it. Every FAIL is fixed or explained to the user before Step 5. Apply only edits that stay inside the fact bank.

## Step 4: Build and check

Inside the offer folder:

```bash
python3 ../../../tools/check_tex.py *.tex   # add cover_letter.md if there is one; fix every finding
pdflatex -interaction=nonstopmode -jobname=CV CV_<Company>.tex
python3 ../../../tools/verify_pdf.py CV.pdf --pages 1 --ascii-dates --contains "<key term>" ...
pdftotext -layout CV.pdf - | head -60
rm -f *.aux *.log *.out
```

- One page; dates as ASCII ranges; contact details present as text.
- **Keyword coverage table** in `offer.md`: covered / synonym-only / missing (the user has it: add it, rebuild) / missing (gap: leave it out).
- If the CV overflows, cut by relevance to this offer, never by squeezing margins, and never cut the fact the letter relies on.

## Step 5: Apply

- **Ask before submitting,** unless "My settings" says to submit without asking. Show the role, the company, the gaps and the PDF path.
- Fill the form using "Answers to reuse" and the site mechanics in the tracker. Read every field back before submitting.
- Stop and tell the user for: government IDs, passwords, account creation, CAPTCHAs, consents they have not approved for this form, and any question without a confirmed answer.
- Free-text boxes: claims only from the CV or letter sent; count characters with a script when there is a limit.

## Step 6: Record

Update the tracker row right after submitting (status, date, answers given, ids), and the responses table when relevant. Report in a few lines: what was sent, the gaps, anything the user must do.
