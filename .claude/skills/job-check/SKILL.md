---
name: job-check
description: Run one job-offer check on Computrabajo, Bumeran, ZonaJobs, Indeed and Glassdoor with recent-offer filters, skip every offer already in the tracker, and apply to the new ones that fit. Use when the user says "check for new offers" or for a scheduled check.
---

# Job check

Adapted from the `/scrape` and `/rank` workflow of the open-source ai-job-search project, for job sites in Argentina. The rules live in `notes/applications-tracker.md` and `AGENTS.md`. This skill is the procedure; when they disagree, the tracker wins.

The scripts below read public result pages in the user's own Chrome. They were written in late 2026: when a site changes its page, fix the selector and note it in the tracker. Keep the number of searches low and respect each site's terms.

## 0. Before searching

1. Read the tracker by section, never whole:
   ```bash
   awk '/^## /{p=/instructions|mechanics|Answers|Workflow|Needs user/}p' notes/applications-tracker.md
   awk '/^## /{p=/^## Offers/}p' notes/applications-tracker.md | tail -n 8
   awk '/^## /{p=/^## Search log/}p' notes/applications-tracker.md | tail -n 4
   ```
2. Compute the date window: offers posted on or after today minus 7 days.
3. Get the ids already in the tracker: `python3 tools/known_ids.py`. Paste each list into the `K` constant of the scripts below.
4. Choose the queries from the target roles in `AGENTS.md`, "My settings": role names in Spanish and English, plus the main tools or specialities of the field. Save the list that works in the tracker. Below, `<q>` is one query in lower case with hyphens, e.g. `analista-contable`.
5. Never navigate a tab where the user is in the middle of filling a form.

## 1. Search (results only, no reading yet)

Print only offers whose id is not in `K`.

**Computrabajo**: read the unfiltered lists (pages 1 to 3) and keep the cards by the age text on each card. Set `D` to the days since the last check. The script runs in the background, because one blocking call with all queries times out. Run it from an ar.computrabajo.com tab and **do not navigate that tab until `__done` equals `__nq`**.

```js
const K='<CT8 list>'.split(' '), D=1;
const qs=['<query-1>','<query-2>'];
const fresh=age=>/minuto|hora|Ayer/i.test(age)||((age.match(/Hace\s*(\d+)\s*d/i)||[])[1]<=D);
window.__x=[];window.__done=0;window.__nq=qs.length;const seen={};
const run=async q=>{for(const pg of [1,2,3]){let n=0;try{const d=new DOMParser().parseFromString(await (await fetch('/trabajo-de-'+q+(pg>1?'?p='+pg:''))).text(),'text/html');
 d.querySelectorAll('article').forEach(a=>{const t=a.querySelector('h2 a');if(!t)return;const ps=[...a.querySelectorAll('p')].map(p=>p.textContent.replace(/\s+/g,' ').trim()).filter(x=>x&&!/Oferta oculta/.test(x));
  const age=ps.find(x=>/^(Hace|Ayer)/i.test(x))||'?';if(!fresh(age))return;n++;const h=(t.getAttribute('href')||'').split('#')[0],id=h.slice(-32,-24);
  if(seen[id]||K.includes(id))return;seen[id]=1;window.__x.push({q,id,h,age,t:t.textContent.trim().slice(0,45),p:ps.filter(x=>x!==age).slice(0,2).join(' / ').slice(0,45)})})}catch(e){}
 if(n<5)break}window.__done++};
(async()=>{for(let i=0;i<qs.length;i+=4)await Promise.all(qs.slice(i,i+4).map(run))})();'started'
```

Then poll `window.__done+'/'+window.__nq` and read the results in slices: `window.__x.slice(0,12).map(o=>o.id+'|'+o.age+'|'+o.t+'|'+o.p).join('\n')`. `o.h` is the offer's path. The date line under the description is the real posting date to check.

**Bumeran and ZonaJobs**: `https://www.bumeran.com.ar/empleos-publicacion-menor-a-7-dias-busqueda-<q>.html`; ZonaJobs uses the same URL on zonajobs.com.ar. Read the `h1` count; "0 empleos" means none (the cards below it are suggestions, not results).

**Indeed**: `https://ar.indeed.com/jobs?q=<q>&l=<City>&fromage=1`. **Wait about 6 seconds between searches**: many quick searches trigger a human check.

```js
const K='<INDEED list>';
const sim=[...document.querySelectorAll('h1,h2,h3,div,span')].find(e=>e.childElementCount==0&&/similares/i.test(e.textContent.trim())&&e.textContent.trim().length<40);
const as=[...document.querySelectorAll('a[data-jk]')].filter(a=>!sim||!(sim.compareDocumentPosition(a)&Node.DOCUMENT_POSITION_FOLLOWING));
const seen={};const all=as.filter(a=>!seen[a.dataset.jk]&&(seen[a.dataset.jk]=1));
document.title.slice(0,20)+' | '+all.length+'\n'+all.filter(a=>!K.includes(a.dataset.jk)).map(a=>{const c=a.closest('td,.job_seen_beacon,li')||a;const co=c.querySelector('[data-testid="company-name"]');return a.dataset.jk+' | '+a.textContent.trim().slice(0,55)+' | '+(co?co.textContent.trim().slice(0,22):'')}).join('\n')
```

**Glassdoor**: `https://www.glassdoor.com.ar/Empleo/argentina-<q>-empleos-SRCH_IL.0,9_IN15_KO10,<10+len(q)>.htm?fromAge=1`. Results stop at the "Empleos similares" heading.

```js
const K='<GD6 list>';
const sim=[...document.querySelectorAll('h1,h2,h3,div,span')].find(e=>e.childElementCount==0&&/^Empleos similares$/.test(e.textContent.trim()));
const cards=[...document.querySelectorAll('li[data-test="jobListing"]')].filter(c=>!sim||!(sim.compareDocumentPosition(c)&Node.DOCUMENT_POSITION_FOLLOWING));
cards.length+'\n'+cards.filter(c=>!K.includes((c.getAttribute('data-jobid')||'').slice(-6))).map(c=>c.getAttribute('data-jobid')+' | '+c.innerText.replace(/\s+/g,' ').slice(0,85)).join('\n')
```

Tool output can be cut: keep lines short, or store results in `window.__x` and read them in slices.

**Human checks, any site:** a CAPTCHA, "Security Check", "Un momento…", "Verificá que sos un ser humano" or a Cloudflare page. Never try to pass it. Leave the tab on it, tell the user, add it to "Needs user" and carry on with the other sites. When the user says it is passed, run what was missed.

## 2. Triage

For each new result, decide from title, company and location first. Skip at once (and record) roles outside the targets, work models or locations the user does not accept, and reposts of a job already in the table.

When three or more results look like possible fits, you may dispatch the `posting-scorer` agent with their URLs and the rubric below; otherwise read them yourself.

**Rubric:**
- Gates (any failure = skip, record the quoted reason): posted before the date window; a language or level the user does not have; a mandatory ("excluyente") requirement they lack; a contract type or work model they do not accept.
- Score 0-100 each: technical match, experience match (function, not title), career fit with the target roles. Overall = 0.35 technical + 0.35 experience + 0.30 career. Apply at 60 or more; between 45 and 59 only if the gaps are "valued" rather than required; below 45 skip.
- Score caps, to calibrate with the user's own results (`outcome` skill):
  - The title is above the user's seniority: experience score at most 50, unless the posting asks for no more years than they have.
  - A mandatory core tool or method they lack: overall at most 44, so skip.

## 3. Apply to each fit

Follow the `apply` skill for each offer that passes, including its question before submitting.

## 4. Record

- Add every result read to the offers table: applied, needs user, or skipped with the reason. Put each id in the row so `tools/known_ids.py` finds it next time (Glassdoor ids as `(123456)`).
- Add one line to the search log: sites, filters, time, result.
- Report: one line if nothing new; otherwise what was applied, what needs the user, and what was skipped.
