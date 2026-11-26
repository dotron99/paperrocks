# Abstract

## 1. Before writing

1. What question does the paper answer, and why was it still open?
2. What did the study actually do (design, sample or corpus, analysis)?
3. What is the headline result, with an effect size and CI if the design has them?
4. What is the tightest implication that the evidence supports?

## 2. Default length and shape

Aim for one paragraph, about 150-250 words, unless the target journal states a limit (many education and communication journals ask for 150, 200 or 250 words; some heritage and design journals allow more). About 5-8 sentences. One message per sentence, with its reason or evidence inside the sentence.

The default arc is:

1. **Setting or question.** What the paper is about, concretely, in one sentence. Not a history of the field.
2. **Gap.** What is missing, conflicting or untested, and why existing work does not settle it. Name or clearly point to the closest work if a citation is available.
3. **Approach.** Design, data and analysis in one or two sentences (sample or corpus, the comparison, the analytic approach). Mention a preregistration or frozen analysis plan if one exists.
4. **Headline result.** One or two findings, with effect sizes and CIs when they exist. If the number is not in the source, write `[TODO]`. Do not stop at "the results could prove useful".
5. **Optional last sentence.** A scoped implication, a secondary finding that changes how the headline is read, or (for a resource paper) how to access the material.

## 3. Variants by type

| Type | Adjust the default as follows |
|---|---|
| Quantitative experiment or survey | The result sentence must carry an effect size and CI, or `[TODO]`. Name the comparison group. |
| Secondary data analysis | Name the source and the new question. Do not write as if the data were collected for this study alone, unless they were. |
| Qualitative | The "result" is a clearly stated interpretive finding, typological distinction or mechanism, grounded in the corpus. Do not invent a prevalence percentage. |
| Mixed methods | State the integrated finding, not two disconnected results. |
| Systematic review | Name the protocol (for example PRISMA), the body of evidence (k, and date of search if known), and the synthesis finding. A PRISMA count is not a substitute for a result. |
| Theory or conceptual | End with what the account explains or makes distinguishable, not with a fake empirical number. |
| Design or practice-led | Organise around the design choices under test and what was learned in use or evaluation, not a feature list. |
| Dataset or resource | Include scale or coverage, the checkable difference from the closest resource, access or licence if known, and one finding the resource already supports. |

## 4. Rules

- A reader should be able to name the question, the gap, the approach and the headline result after one pass.
- The abstract and the introduction must state the same claims at the same strength.
- No limitations, funding apologies or "more research is needed" in the abstract.
- No dashes used as punctuation; a colon is fine when it introduces a list, a handle or a result.
- No sentence ends with ", making …" or a similar participial restatement.
- At most one logical connector (*however*, *thus*, *moreover*) in most abstracts; sentence order should carry the logic.
- Every evaluative word (*larger*, *stronger*, *the first*) is made concrete in the same sentence.
- Do not invent a number to make the abstract look finished.

## 5. Checklist

- [ ] Headline result is present, or is an explicit `[TODO]`
- [ ] Gap is stated, and is not only "little research has been done"
- [ ] Approach is specific enough to picture (design and sample or corpus)
- [ ] Same claim strength as the introduction
- [ ] British spelling; no punctuation dashes; no stock AI phrases
- [ ] `python3 scripts/check_draft.py` has been run
