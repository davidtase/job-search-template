# Writing style for CVs, cover letters and profile texts

Every application text has to read as written by the user, not by an AI tool. This file is the checklist for that. It applies to CVs, cover letters, LinkedIn text and answers pasted into application forms, in any language.

## Facts first

- Write only what is confirmed: in the fact bank, in an earlier CV, or said by the user. If an offer asks for something unconfirmed, ask before writing it.
- When a requirement is not met, say it once, in one neutral sentence, and move on to what covers it.
- Use numbers that already exist. Do not invent new ones or round them up.
- Name the things: the equipment, the tool, the place. "PostgreSQL and dbt" is better than "modern data tools".

## What gives a text away

Avoid all of these:

- Em dashes. Use a comma, a colon or a new sentence.
- Enthusiasm formulas: "me apasiona", "me entusiasma la oportunidad", "I am excited to apply", "I am passionate about".
- Empty qualifiers: "sólida experiencia", "amplia trayectoria", "orientado a resultados", "proven track record", "highly motivated", "robusto", "integral".
- Consultant verbs: "aprovechar", "potenciar", "impulsar", "leverage", "spearhead", "drive", "delve", "foster".
- Lists of three adjectives or three abstract nouns in a row.
- "No solo X, sino también Y" and "not only X but also Y".
- Opening with a compliment to the company or with its mission statement copied from the offer.
- A closing paragraph that repeats the letter.
- Rhetorical questions.

## Plain does not mean casual

Avoiding AI phrasing must not push the text into a chatty voice. Avoid:

- Confessional or chatty lines: "prefiero decirlo de entrada", "I'd rather say so than dress it up".
- Colloquial verbs and turns.
- Telling the career as a story, or explaining feelings about the job.
- Informal closings: "Gracias por el tiempo".

Use the sober verbs of a professional letter: "realicé", "desarrollé", "implementé", "me postulo a", "quedo a disposición"; "I carried out", "I developed", "I am applying for".

## What to do instead

- First person, past tense for finished work, present for current work.
- Short sentences mixed with a few longer ones. One idea per sentence.
- Mirror the offer's own terms where they are true, without copying whole phrases.
- End with one short formal line.

## Cover letters

The fixed structure, the skeleton and the fact bank are in `cover-letter-plot.md`. In short:

- One page, 300 to 420 words.
- Do not reuse the opening or the closing sentence of an earlier letter. Read the previous letters in `offers/` before writing a new one.
- For uploads: LaTeX letter `Cover_Letter_<Company>.tex`, compiled with `pdflatex -jobname=Cover_Letter`, next to `offer.md`.
- For web forms: `cover_letter.md` with plain paragraphs and no markdown symbols.

## Emails to a person

An application sent by email is read by a person, so it is not the cover letter pasted into the body.

- 120 to 200 words: the role, two or three concrete facts with the CV attached for the rest, the main gap in one sentence, the practical points the posting asks for, one closing line.
- Do not walk through the posting's requirements one by one.

## CVs

- Each bullet starts with what the user did and ends with the result or the tool. No bullet without a fact in it.
- The summary states the experience, then the aim. The aim must not read as experience the user does not have.
- Skills that are not tied to a job or project go in the skills section only.

## How far a claim may be reframed (interview backtrack test)

Every sentence must survive this question: could the user explain it in an interview without backtracking ("well, what I really meant was...")? If not, it goes too far.

- **Fine:** putting the most relevant experience first, using the offer's own term when it names the same thing, stressing one side of a broad job.
- **Flag to the user:** mixing academic and industry work in one claim that reads as all industry; using the offer's exact terminology when the real work was adjacent. After drafting, say: "This bullet is a stretch because X. Keep, soften or drop?"
- **Never:** experience the user does not have, or a domain they have not worked in.

## Free-text fields in application forms

- Every claim must already be in the CV or letter sent for the same offer, or in the fact bank.
- Count characters and words with a script, never by eye: portals cut text silently.
- Studies in progress are written as in progress.

## Check before delivering

1. Run `python3 tools/check_tex.py <file>`.
2. Read the text aloud. Anything the user would not say in an interview gets rewritten.
3. Compare each claim against its source.
4. Run `pdftotext -layout` on the PDF and read the output.
