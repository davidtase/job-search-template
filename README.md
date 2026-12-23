# Job search template

A working folder for a job search with CVs in LaTeX and an AI agent (made for [Claude Code](https://claude.com/claude-code); other agents can read `AGENTS.md` too). You give it an offer. It checks the posting, compares it with your confirmed facts, tailors a one-page CV and a cover letter, runs checks on the PDF and records the application in a tracker.

It was built for a search in Argentina, so the `job-check` skill covers Computrabajo, Bumeran, ZonaJobs, Indeed and Glassdoor. The rest works for any country.

**Keep your own copy private.** Once you use it, it holds your phone, address, salary and every application, and git keeps all of it in the history even after you delete a file.

## Set it up

1. Create a **private** repository from this one: on GitHub, "Use this template" and choose Private, or clone it and push it to a new private repository.
2. Install the tools (Debian or Ubuntu):
   ```bash
   sudo apt install python3 poppler-utils texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-lang-spanish
   ```
3. Put your current CV and any other personal documents in `private/` (git ignores that folder).
4. Open Claude Code in the folder and type: **"Do the first-time setup in AGENTS.md"**. It reads your CV, asks you what is missing, and fills in your settings, your fact bank and your base CV.
5. For the job-site checks and the forms, install the Claude in Chrome extension and sign in to the job sites yourself.

## Adapt it to your role

Nothing is tied to one profession. The setup asks for your target roles and writes them in these places, which you can edit at any time:

| What | Where |
|---|---|
| Target roles, seniority, location, languages, salary | `AGENTS.md`, "My settings" |
| Your experience, results and what you must never claim | `notes/cover-letter-plot.md`, "Fact bank" |
| Which job to put first in the letter for each kind of offer | `notes/cover-letter-plot.md`, table under "The plot" |
| Which offers to accept or skip | `notes/applications-tracker.md`, "User's instructions" |
| Search words for the job sites | chosen from your target roles at the first `job-check`, then saved in the tracker |
| Sections of the CV | `cv/CV.tex`: remove Projects or the GitHub link if your field does not use them, and add others such as Certifications |

## Use it

| Say | What happens |
|---|---|
| "Apply to this offer: <URL or text>" | `apply`: fit check, CV, letter, PDF checks, form, tracker |
| "Check for new offers" | `job-check`: searches the job sites and applies to what fits |
| "I have an interview with <company>" | `interview`: prep pack and mock interview |
| "<Company> rejected me" / "Which applications went quiet?" | `outcome`: records it, drafts follow-ups |
| "How is the search going?" | `report`: dashboard from the tracker |
| "What should I learn next?" | `upskill`: skill gaps across the offers, with a study plan |
| "Update my profile from my repos" | `expand`: proposes new facts for you to confirm |

By default the agent asks before it submits each application. You can change that in `AGENTS.md`, "My settings".

## What is here

| Path | Contents |
|---|---|
| `AGENTS.md` | The rules and your settings. `CLAUDE.md`, `GEMINI.md` and `.github/copilot-instructions.md` point to it. |
| `notes/cover-letter-plot.md` | Structure of the cover letters and your **fact bank**: the only facts the agent may use. |
| `notes/writing-style.md` | How the texts have to read, so they do not sound like an AI tool. |
| `notes/applications-tracker.md` | Every offer read, applied or skipped, your form answers and how each job site works. |
| `notes/interview-prep.md` | Your STAR examples and answers to hard questions. |
| `template/` | Starting CV (`cv.tex`) and letter (`cover_letter.tex`), and the original resume template. |
| `cv/` | Your base CV. |
| `offers/<role>/<company>/` | One folder per offer. |
| `tools/`, `.claude/` | The checks, skills, agents and hooks. |
| `private/` | Your personal documents, ignored by git. |

## Credits

- CV layout: [Jake's Resume](https://github.com/jakegut/resume) by Jake Gutierrez (MIT), which builds on [sb2nov/resume](https://github.com/sb2nov/resume/).
- Skills, agents and three of the tools: adapted from [ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) by Mads Lorentzen (MIT, see `tools/THIRD_PARTY_LICENSE.md`).
