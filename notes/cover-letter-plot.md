# Cover letter plot and fact bank

This file fixes the storyline of the cover letters and holds the **fact bank**, the only facts that may be used in a CV, a letter or a form. Read it together with `writing-style.md`.

When the user approves a letter, name it here as the model to follow: [path of the approved letter]. Follow its structure and register. Do not copy its sentences.

## Steps

1. Read the offer (`offer.md` in the offer's folder) and the CV already tailored to it. The letter must agree with that CV.
2. List what the offer requires. Mark each item as covered, partly covered or not covered, using the fact bank.
3. If a requirement depends on something not in the fact bank, ask the user. Do not assume.
4. Write the letter with the plot below, in the language of the offer.
5. Run the checks at the end of this file.

## The plot

Six blocks, in this order. One page in total, 300 to 420 words.

| Block | Content | Length |
|---|---|---|
| 1. Opening | The position, by the name the offer uses. Then one sentence that presents the user through the two parts of their profile that matter for this offer. | 2 sentences |
| 2. Closest experience | The job nearest to the offer, with what they did and one or two results with numbers. | 3 to 4 sentences |
| 3. Second pillar | The other job, or the main project named in `AGENTS.md`, "My settings". | 4 to 5 sentences |
| 4. Gap | One neutral sentence that states what is missing. Then what is nearest to it, and why that shortens the learning. Leave this block out if the offer has no real gap. | 3 to 4 sentences |
| 5. Practical requirements | Only the ones the offer asks for: languages, travel, shifts, work model. | 1 to 2 sentences |
| 6. Close | One formal line saying they are available for an interview, then the sign-off and the name. | 1 sentence |

Which job goes in block 2 depends on the kind of offer. Fill this in during the setup:

| Kind of offer | Block 2 | Block 3 |
|---|---|---|
| [target role 1] | [job and what to stress] | [job or project] |
| [target role 2] | [job and what to stress] | [job or project] |

## Skeleton in Spanish

The brackets mark what changes. The wording must change from letter to letter; the order must not.

```
Estimado equipo de selección:

Me postulo a la búsqueda de [puesto, como lo nombra el aviso]. Soy [profesión], con experiencia en [pilar 1] y, actualmente, en [pilar 2].

[Bloque 2: dónde y cuándo, qué hizo, uno o dos resultados con números.]

[Bloque 3: el otro trabajo o el proyecto principal, en los términos que le sirven a este aviso.]

No tengo experiencia directa con [lo que falta]. Mi base en el área es [formación o proyecto más cercano]. [Por qué lo ya hecho acorta el aprendizaje.]

[Idiomas y disponibilidad, solo si el aviso los pide.]

Quedo a disposición para ampliar esta información en una entrevista.

Saludos cordiales,

[Nombre]
```

For letters in English the plot is the same, in the same sober register: "I am applying for", "I carried out", "I have no direct experience with", "I am available for an interview". No contractions.

## Fact bank

Everything here is confirmed by the user. Anything else needs their confirmation first. Write each new confirmation with its date and where the skill was used (job bullet, or skills section only when the place is not known).

**Identity and contact.** [name, city, phone, email, LinkedIn, GitHub]

**Education.** [degree, institution, years; final project; studies in progress]

**[Employer 1], [Mon YYYY to Mon YYYY].** Title: [exact title].
- [What the user did, the tools, the result with its number]

**[Employer 2], [Mon YYYY to Mon YYYY].** Title: [exact title].
- [What the user did, the tools, the result with its number]

**Own projects.** [name, what it does, stack]

**Skills with no job attached.** [skills section only]

**Languages and certificates.** [language and level; certificates with their dates]

**Not to be claimed.** [tools, methods and credentials the user said they do not have, with the date]

## Format

- Upload: `Cover_Letter_<Company>.tex`, from `template/cover_letter.tex`.
- Web form: `cover_letter.md`, plain paragraphs.

## Checks before delivering

1. One page, 300 to 420 words, six blocks in order.
2. Every claim is in the fact bank and agrees with the CV sent.
3. Every requirement of the offer is matched or named as a gap.
4. `python3 tools/check_tex.py` finds nothing.
5. The opening and the closing differ from the earlier letters.
