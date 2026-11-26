# Claim calibration

Write each claim at the strongest level the evidence supports, and no stronger. Under-claiming in the abstract (hedges, "could prove useful", no number) is as unhelpful as over-claiming.

## 1. Two kinds of statement

| Kind | Examples | How to write |
|---|---|---|
| Position or conceptual claim | the proposed distinction, the reading of a tradition, why a design choice was made | State it as a position: "We argue that …", "The analysis treats … as …". Do not disguise the core idea as a tentative hunch. |
| Empirical claim | group differences, associations, themes, review findings, design outcomes | Use the wording ladder below, with the setting, the effect size and the CI when they exist. |

## 2. Wording ladder (use the highest rung that holds)

| Evidence | Wording that is allowed | Wording that is not |
|---|---|---|
| Preregistered or frozen confirmatory test, with effect size and CI | "We find that … (d = [TODO], 95% CI [TODO])" | Causal language if the design is not causal |
| Planned comparison or well-controlled experiment | "X increased Y relative to Z by …" | "X proves that …" |
| Observational association, secondary analysis, or unplanned test | "X was associated with Y …"; "after adjustment for …" | "X leads to Y" without a design that supports it |
| Qualitative pattern, with data (quotations, incidents, cases) | "Participants described …"; "A recurring pattern was …" | "The data show that all users …"; frequency claims with no counting plan |
| Mixed-methods integration | State what each strand contributes, then the joint claim | Treat a theme as if it were a significant test, or a p value as if it were a lived account |
| Systematic review or meta-analysis | "Across k studies, the pooled effect was …"; "The evidence is inconsistent on …" | "This review proves …" from a narrative of selected papers |
| Conceptual argument or design rationale | "We propose …"; "The model distinguishes …" | "We show empirically …" when there is no test |
| No evidence in the source | `[TODO: evidence for this claim]` | Any invented number, quotation or citation |

## 3. Claim map

```text
| # | Claim (as it should appear) | Evidence (table, figure, quotation, test) | Effect size and CI | Strongest supported wording | Scope words needed |
| 1 | explanation labels raised trust relative to a snippet baseline | Table 2, confirmatory test T1 | d = [TODO], 95% CI [TODO] | "raised trust relative to snippets" | in this sample and on this item set |
| 2 | the effect is the first demonstration in education | none in the manuscript |  | not supported; state the specific difference from closest work instead | drop "the first" unless the literature search is reported |
```

If a number, test or quotation is not in the source, write `[TODO]`. Do not fill it.

## 4. Numbers: headline, supporting, table-only

| Role | Where | Guide |
|---|---|---|
| Headline | abstract, and usually the introduction | one or two findings that carry the main claim, each with an effect size and CI when the design has them; a sample size if it defines the study |
| Supporting | introduction or the opening of results | a small set of scoped findings (moderation, a second outcome, a robustness check) |
| Table-only | results tables, appendices, supplements | secondary outcomes, every item-level mean, extra robustness checks |

Write the claim first, then attach the number: "Explanation labels raised trust relative to snippet search (d = [TODO], 95% CI [TODO])", not a stack of unmarked statistics.

## 5. Mixed or null results

- In the abstract and introduction, state the finding that the paper is built on, with its scope. A null result can be the headline if that is the contribution. Do not hide a null confirmatory test behind a significant exploratory one.
- Do not claim "positive effects throughout" if only some outcomes or conditions moved.
- Record every loss, failed check and limitation in the report, for the discussion.

## 6. Causal language, "the first", and significance

- Causal verbs (*increased*, *led to*, *the effect of*) require a design that supports them. Otherwise use association or contrast language.
- "The first" needs a scoped claim and a search or review that could have found a predecessor. Prefer the specific difference from closest work.
- "Significant" is not a finding by itself. Pair every inferential test with an effect size and a confidence interval when those are in the source, or mark `[TODO]`.
- Do not write "this proves" from a single study.
