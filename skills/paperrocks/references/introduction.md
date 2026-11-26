# Introduction

## 1. The job of the introduction

A reader who finishes the introduction should know: the question, the closest work, the gap and why it is not already closed, what this study does, and the headline result. If that information starts only in paragraph 3, the introduction has failed.

## 2. Where the gap goes

Put the gap in **paragraph 1 or paragraph 2**.

- Paragraph 1 may open with a concrete setting or with the closest work, but it must not be a generic tour of a technology, a sector or "the digital age".
- By the end of paragraph 2, the reader should be able to say what is missing, under which condition, and why existing studies (name at least one) do not settle it.
- The checkable difference from closest work belongs next to the gap, not in a later literature dump.
- Generic background, if it is needed at all, is at most two sentences and must serve the gap.

Late-gap pattern to reject: two paragraphs on the importance of a field, then one sentence that "no one has yet studied X", with no reason why a nearby method or finding cannot simply be reused.

## 3. A reliable plan (about 5-8 paragraphs)

1. **Setting and stake.** One concrete situation or decision the paper is about, and why it matters now. No stock importance claims.
2. **Closest work and gap.** Credit specific studies. State what they showed. State the missing piece and the reason (a population not sampled, a mechanism not measured, a design that cannot separate two accounts, a resource that does not exist, a concept that lumps together unlike cases).
3. **Why the obvious next step is not enough.** If a standard instrument, a CNN-style exit head, a familiar survey item, or a previous coding scheme looks portable, say why it may not be. If you cannot say why, the gap is not yet a gap: write `[TODO]`.
4. **This study.** Design, data and analysis, in plain terms. Mention a preregistration or frozen analysis plan when one exists.
5. **Headline result.** The main finding, with its effect size and CI or the central qualitative or conceptual claim. Scope mixed results. Use `[TODO]` if the number is not in the source.
6. **Optional stance or map of the paper.** Only if the evidence supports a claim about the field, or if the journal expects a short roadmap. Do not preview limitations here.

Shorter journals may compress 1-2 and 4-5. Do not compress by dropping the gap or the headline result.

## 4. Adjustments by type

| Type | What to emphasise |
|---|---|
| Quantitative experiment or survey | The comparison and the claim it can and cannot support; preview the confirmatory test. |
| Secondary data analysis | Credit the data's origin and licence or permission status if that is part of the paper's conditions of use; state the new question clearly. |
| Qualitative | The account that is currently unsatisfying, and the analytic approach that will produce a different one. |
| Mixed methods | Why one strand cannot answer the question alone, and how integration is planned. |
| Systematic review | Why a new synthesis is needed now (new evidence, unresolved conflict, outdated review); name the closest review. |
| Theory or conceptual | A tension between existing accounts; the proposed distinction; what it buys the field. |
| Design or practice-led | The situation of practice and the two or three design choices, not a catalogue of features. |
| Dataset or resource | The missing resource, the closest existing one, and a first result the new resource makes possible. |

## 5. Rules

- First sentence of each paragraph is the paragraph's message.
- Credit before criticism. Be specific: names, findings, limits.
- Keep the headline result consistent with the abstract and the claim map.
- No limitations, cost apologies or "we do not claim causality" disclaimers in the introduction. If a scope word is essential, fold it into the claim ("in this sample", "on self-report trust items").
- Short sentences at the pivots (gap, reason, idea, finding). Other sentences should carry a relation (*because*, *while*, *whereas*, *by*, *which*).
- Do not repeat the same claim in two paragraphs. A contributions list, if the journal expects one, must not restating the results paragraph word for word.
- No punctuation dashes; no stock AI phrases; British spelling.

## 6. Checklist

- [ ] Gap is in paragraph 1 or 2
- [ ] Closest work is named, with one checkable difference
- [ ] It is clear why a nearby method or finding cannot simply be ported
- [ ] Headline result is stated, or marked `[TODO]`
- [ ] No generic two-paragraph preamble
- [ ] `python3 scripts/check_draft.py` has been run
