# Style rules

`scripts/check_draft.py` enforces the mechanical subset of these rules. British spelling and the dash rule are house style for this skill, not a claim about every journal.

## 1. Spelling and punctuation

- Use British spelling in drafted prose (*analyse*, *behaviour*, *favour*, *organisation*, *modelling*, *labelled*, *defence*, *licence* as a noun). Keep original spelling inside quotations and in proper names and official titles.
- No em dash (—, Unicode, or LaTeX `---`) and no spaced en dash used as punctuation. Rewrite with a colon, a comma, a short second sentence or parentheses.
- Numeric ranges may use a hyphen or an unspaced en dash (2-3, 2–3). Hyphenated compounds are fine (*mixed-methods*, *pre-registered* if you hyphenate; *preregistered* is also acceptable, but stay consistent).
- Colons are allowed when they introduce a list, an example, a handle or a result. Do not sprinkle them in every sentence.
- Contractions are usually too informal for the manuscript; they are fine in the report to the authors.

### Rewrite dashes like this

| Instead of | Write |
|---|---|
| The result — unexpectedly — was null. | The result, unexpectedly, was null. |
| There is a tradeoff — accuracy or speed. | There is a tradeoff between accuracy and speed. |
| The answer is simple — the gap is earlier than it looks. | The answer is simple: the gap is earlier than it looks. |

## 2. Words to use, words to avoid

Use freely when they are true: show, find, argue, suggest (for a cautious empirical claim, not as padding), in contrast, whereas, rather than, specifically, in particular.

Make these concrete in the same sentence, or do not use them: *novel*, *new*, *robust*, *general*, *important*, *significant* (pair with a test and an effect size), *the first* (needs scope), *crucial*.

### Stock AI phrases (do not use)

delve · tapestry · landscape · navigate (as a vague verb for doing the work: "navigate the challenges") · it is worth noting · a must-read · pivotal · paradigm shift · unlock the potential · seamlessly · a myriad of · in the realm of · it can be seen that · simple yet effective · has attracted increasing attention · plays an important role (bare) · comprehensive experiments demonstrate · in order to (prefer *to*) · underscoring the importance · shedding light on · at the end of the day

### Never in the manuscript voice

- Workflow traces: *supplied*, *provided results*, *according to the user*, *in the notes you shared*
- Move labels: **Gap.**, `[intro.insight]`, "History → gap"
- "Table 2 shows that …" as the opening of a result; write the claim and cite the table
- Disclaimers in the abstract or introduction: *one limitation is*, *we leave this to future work*, *this does not establish*
- Downgrading the core idea: *our hypothesis is*, *we conjecture* (for the main claim)

## 3. Sentence rhythm

- Aim for a mix: short sentences at the pivots (the gap, the reason, the idea, the headline finding), and longer sentences that carry a relation through *because*, *while*, *whereas*, *by*, *which*, *so that*.
- A useful average is about 18-28 words, with a few short pivots. Do not write a run of three or more sentences under 15 words, and do not let a sentence wander past about 45-50 words without a good reason.
- Keep a claim and its evidence in one sentence when you can: "Explanation labels raised trust relative to snippets (d = 0.xx, 95% CI [ll, ul])."
- Do not merge sentences by tacking on ", making …", ", enabling …", ", highlighting …", ", underscoring …", ", bringing …", or ", extending …". Prefer *because*, *while*, *by*, *which*, or a full stop.
- Use at most one or two contrastive maxims ("X is not Y") for the thesis. State the rest as plain fact.
- Do not start several paragraphs with the same word.

## 4. Paragraphs

- The first sentence is the paragraph's message.
- Old information first, new information last.
- Subject and verb early; long modifiers after the main clause.
- Compare like with like ("Unlike the snippet condition, the explanation condition …", not "Unlike the snippet condition, we …").
- Never mix *although … but*.
- Define a term at first use.

## 5. Checklist

- [ ] British spelling in the author's prose
- [ ] No punctuation dashes; few trailing participial clauses
- [ ] No stock AI phrases
- [ ] Pivots are short; other sentences carry a relation
- [ ] `check_draft.py` reports no ERROR; each WARN is fixed or justified
- [ ] Every number has a source in the claim map, or is `[TODO]`
