---
name: paperrocks
description: Audit or draft a journal article for general academic fields (social science, education, communication, HCI, digital media, digital heritage, and neighbouring areas). Use when the user asks to audit a paper without rewriting it first (route, claim map, three structural failures, redesigned Figure 1, unsupported numbers left as TODO), or to draft the title, abstract, introduction, methods, results, discussion or figure plan. Leave missing numbers, citations and results as [TODO]. Never invent them. Not specialised for ML or CV conference papers.
---

# paperrocks: audit and draft journal articles

Turn a manuscript, a set of results, or a research brief into a clear journal article: one that names the gap early, maps every claim to evidence, and shows the main finding in Figure 1.

The skill is written for journals such as *Computers in Human Behavior*, *British Journal of Educational Technology*, *New Media & Society*, *Computers & Education*, and digital heritage journals. It is not a machine-learning conference skill. For CVPR, ICCV or NeurIPS-style papers, use Best-Paper-Writing-Skill instead.

Two modes, and a hard rule for both: **never invent numbers, references, datasets, quotations or results**. If a fact is missing, write `[TODO: …]` and ask once.

House style is fixed: British spelling; no em dashes and no en dashes used as punctuation; no stock AI phrases; no trailing ", making …" clauses. Numeric ranges (2-3 or 2–3) and hyphenated compounds are allowed.

## When to audit, when to draft

**Audit mode** (default if the user pastes a paper and has not asked you to rewrite it, or says "audit", "review the structure", or gives the trigger sentence below): do not rewrite the paper first. Output the route, the claim map, the three most serious structural failures, and a redesigned Figure 1 plan. Leave unsupported numbers as `[TODO]`.

**Draft mode** (if the user asks you to write or revise the title, abstract, introduction, methods, results, discussion or figures): complete the audit steps first, show the plan, then draft. Facts and numbers already in the user's material stay verbatim.

Audit trigger sentence, if the user wants a short prompt for another agent:

```
Use paperrocks to audit this paper. Do not rewrite it first. Output the route, claim map, three structural failures, and a redesigned Figure 1. Leave unsupported numbers as TODO.
```

## Workflow

Do not write manuscript prose before the route and claim map exist. In audit mode, stop after the audit deliverable. In draft mode, continue through the section drafts.

### Step 0: Intake

Collect, from the manuscript or the user's brief:

- the research question and the setting
- the closest prior work, and one checkable difference
- the gap (what is missing or fails, under which condition, and why)
- the design, data and analysis, including any preregistration or frozen analysis plan
- the results, with effect sizes and confidence intervals if they exist
- the intended journal or field, if known

If a required item is missing (question, gap, closest work, or a result that the abstract or introduction wants to claim), ask once in a short list. If the user cannot answer now, continue with `[TODO: …]`. Do not fill a hole with a guess.

Never print or repeat participant identifiers or other personal data if they appear in notes or data files.

### Step 1: Claim, tension, closest work, headline result

Write these for the report, not for the paper:

- **Claim**: We show that [finding] [in which setting], because [reason], with [effect size and CI, or `[TODO]`].
- **Tension**: tradeoff / missing explanation / untested assumption / conflicting findings / open question / belief overturned / method that does not travel.
- **Closest work**: one or two studies, and one difference a reader can check (sample, mechanism, measure, design, context, analysis, or claim).
- **Headline result**: the one or two findings that must appear in the abstract. If the number is not in the source, write `[TODO]`.
- **Stance** (optional): what the work changes for the field, only if the evidence supports more than "significant on this test".

### Step 2: Route

Load `references/routing.md`. Choose one paper type. Note the abstract arc and the introduction plan, including where the gap must appear (paragraph 1 or 2).

Types:

1. Quantitative experiment or survey
2. Secondary data analysis
3. Qualitative
4. Mixed methods
5. Systematic review
6. Theory or conceptual
7. Design or practice-led
8. Dataset or resource

### Step 3: Claim map

Load `references/claim-calibration.md`. List every claim the paper makes or wants to make, the evidence that supports it (table, figure, quotation, effect size, CI, test), the strongest wording that evidence allows, and any scope words the claim still needs. Mark headline / supporting / table-only numbers. Unsupported claims stay `[TODO]`; do not upgrade them.

### Step 4: Audit the structure (always)

Name **three structural failures**, the ones that most damage the paper's chance of being read and believed. Look first for these patterns:

1. The introduction takes too long to start. Generic field or technology background occupies the first two paragraphs, and the gap is a single late sentence.
2. The abstract names the design but has no headline result (no effect size, CI, or clearly scoped finding). It says the work "could prove useful" instead of saying what was found.
3. Figure 1 explains the topic ("what is X") rather than the finding. After reading it, a reader still does not know what this paper showed.
4. Methods or architectures are listed as a catalogue, rather than organised around the two or three design choices the study actually tests.
5. Closest work is missing, or is cited as a pile of names with no checkable difference.
6. Claims run ahead of the evidence (causal language for a cross-section; "the first" with no scope; p values without effect sizes).
7. Results that belong together are split across figures or tables that do not earn their independence.

For each failure: say where it is, why it matters, and the fix. Then plan a redesigned **Figure 1** (`references/figures.md`): a reader should see the main finding at a glance, then (if needed) a compact diagram of the design.

In audit mode, deliver Step 8's audit report and stop, unless the user asks you to draft.

### Step 5: Skeleton, then draft

Load `references/introduction.md` and `references/abstract.md`. One line per introduction paragraph (the message is the first sentence); one line per abstract sentence. Then:

- The gap belongs in paragraph 1 or 2, not later.
- Closest work is named, with one checkable difference, before or beside the gap.
- The abstract carries a headline result. If the number is unknown, use `[TODO]`.
- Generic field background gets at most two sentences.
- Pivot sentences (the gap, the reason, the idea, the headline finding) stay short and plain.

Then draft, in the authors' voice ("we", "this study"). Never describe the user's material as "supplied", "provided" or "reported by the user".

**Title.** Prefer a title that names the finding or the tension, not only the topic. Keep it specific enough to search. Do not use an em dash or a colon-plus-dash flourish.

**Abstract.** Follow `references/abstract.md`. Default arc: setting or question, gap, approach, headline result, optional implication. Journal word limits override the default length.

**Introduction.** Follow `references/introduction.md`. Credit specific prior work, state the gap and why it matters, name the closest study and the difference, then preview the design and the headline result. Do not end the introduction with limitations.

**Methods.** Follow `references/methods.md`. Report enough for replication or transparent evaluation. Align with the relevant standard in `references/reporting-standards.md` (APA JARS, COREQ, PRISMA, and a frozen analysis plan or preregistration when one exists). Missing procedure details are `[TODO]`.

**Results.** Follow `references/results.md`. Lead with the claim, then the evidence. Give effect sizes and confidence intervals when the design has them; do not let a p value stand alone. Do not invent a statistic.

**Discussion.** Follow `references/discussion.md`. Answer the question, place the result against closest work, state what can and cannot be claimed, and keep limitations here (not in the abstract or introduction).

**Figures.** Follow `references/figures.md`. Build a figure plan from the claim map. Figure 1 carries the finding. Merge figures that do not each earn a separate claim. Do not invent curves, cell values or qualitative examples.

Load `references/style-rules.md` while drafting.

### Step 6: Output

- If the user has a journal template or a Word or LaTeX file, write into that format.
- Otherwise write Markdown (`# Abstract`, `# Introduction`, and so on).
- Manuscript text contains no workflow labels and no bracketed notes other than `[TODO: …]`.

### Step 7: Check

Run `python3 scripts/check_draft.py <files>` on the drafted sections (or on the original, in audit mode, if a text file is available). Use `python3`.

- Fix every `ERROR` (dashes used as punctuation, stock AI phrases, workflow traces, "although … but").
- Treat every `WARN` as something to revise or to justify in the report (participial tails, American spelling where British is required, long sentences, boilerplate).
- `NOTE`s are information, including the count of remaining `[TODO]` placeholders.

Then reread:

- The gap is in paragraph 1 or 2; closest work is named with a checkable difference.
- The abstract has a headline result, or an explicit `[TODO]`.
- Every claim matches the claim map; nothing is stronger than the evidence.
- Abstract, introduction and discussion use the same claim at the same strength.
- British spelling; no punctuation dashes; no stock AI phrases; no trailing ", making …" clauses.
- No participant identifiers or other personal data have been introduced.

### Step 8: Deliver

**Audit mode**

1. Route (type, tension, reason, abstract arc, introduction plan).
2. Claim map.
3. Three structural failures, each with a fix.
4. Redesigned Figure 1 plan (what the reader should learn in one look, panels, caption takeaway, material still needed).
5. List of `[TODO]` items and questions for the authors.
6. Checker summary, if a source file was checked.

**Draft mode**

1. The drafted sections.
2. A short report: claim, route, claim map, figure plan, checker summary, `[TODO]` list, and notes for the limitations subsection (weaknesses kept out of the abstract and introduction).

## Hard rules

- Never fabricate numbers, samples, quotations, citations, p values, effect sizes, confidence intervals or results.
- Never cite a source that is not in the user's bibliography or manuscript; mark it `[TODO: cite …]`.
- Never add an AI system, a tool, or yourself as an author.
- Do not put limitations, apologies or future-work disclaimers in the abstract or introduction. Scope mixed findings to the result that is claimed; record the rest in the report for the discussion.
- No generic openings ("has attracted increasing attention", bare "plays an important role").
- Keep terms fixed once introduced.
- No em dash (—, `---`) and no spaced en dash used as punctuation in the title, abstract, introduction or other drafted prose. Rewrite with a colon, a comma, a short second sentence or parentheses. Numeric ranges and hyphenated compounds are fine.
- Do not end sentences with a participial clause that restates significance (", making X possible", ", highlighting Y", ", underscoring Z").
- Do not use stock AI phrases, including: delve, tapestry, landscape, navigate (as a vague verb for doing the work), it is worth noting, a must-read, pivotal, paradigm shift, unlock the potential, in the realm of, a myriad of.
- Name the mechanism or the evidence, not an empty abstraction. If the input does not say how a measure or procedure works, write `[TODO]` and ask.
- Figure and table numbers taken from author notes refer to the author's existing draft. Do not cite them in a new abstract or introduction unless those figures are part of the paper being written.

## Files

| File | Load at |
|---|---|
| `references/routing.md` | Step 2 |
| `references/claim-calibration.md` | Steps 3, 7 |
| `references/introduction.md`, `references/abstract.md` | Steps 4–5 |
| `references/methods.md`, `references/results.md`, `references/discussion.md` | Step 5 |
| `references/figures.md` | Steps 4–5 |
| `references/reporting-standards.md` | Steps 0, 5 |
| `references/style-rules.md` | Steps 5, 7 |
| `scripts/check_draft.py` | Step 7 |

Use `python3`. Attribution: `NOTICE.md`.
