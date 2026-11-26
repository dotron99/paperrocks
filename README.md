# paperrocks

An agent skill for auditing and drafting journal articles in general academic fields, especially social science, education, communication, HCI, digital media and digital heritage.

It works with Claude Code and Codex. Give it a manuscript or a research brief and, in audit mode, it will not rewrite first. It will name the route, map every claim to evidence, list three structural failures, and plan a Figure 1 that shows the finding. Missing numbers stay as `[TODO]`. It never invents results, citations or statistics.

## Attribution

paperrocks is inspired by [Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) by gulucaptain, which is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That skill is tuned for CVPR, ICCV and NeurIPS award papers in machine learning and computer vision. paperrocks keeps the audit and drafting discipline and rewrites the guidance for general journals such as *Computers in Human Behavior*, *British Journal of Educational Technology*, *New Media & Society*, *Computers & Education*, and digital heritage journals. Corpus files, exemplar banks and quoted excerpts from published papers were not copied. See `NOTICE.md` and `LICENSE`.

## Installation

```bash
git clone https://github.com/dotron99/paperrocks.git
cd paperrocks && ./install.sh all
```

`./install.sh claude` installs to `~/.claude/skills/paperrocks`.  
`./install.sh codex` installs to `~/.agents/skills/paperrocks`.  
`./install.sh all` does both. Add `--project` to install into the current repository instead of the home folders.

Restart the agent if the skill does not show up. In Codex you can call it with `$paperrocks`.

## Audit trigger

This one sentence is enough:

```
Use paperrocks to audit this paper. Do not rewrite it first. Output the route, claim map, three structural failures, and a redesigned Figure 1. Leave unsupported numbers as TODO.
```

## What it does

- **Audit mode.** No rewrite first. Output: route, claim map, three structural failures, redesigned Figure 1 plan, and a `[TODO]` list.
- **Draft mode.** Title, abstract, introduction, methods, results, discussion, and the figure plan, after the audit steps.
- **Routes.** Quantitative experiment or survey; secondary data analysis; qualitative; mixed methods; systematic review; theory or conceptual; design or practice-led; dataset or resource.
- **Evidence.** Effect sizes with confidence intervals; a preregistration or frozen analysis plan when one exists; APA JARS, COREQ and PRISMA as they apply. Claims cannot outrun the evidence.
- **Structure.** The gap belongs in paragraph 1 or 2. Closest work is named with one checkable difference. The abstract carries a headline result. Figure 1 shows the finding, not a generic picture of the topic.
- **House style.** British spelling; no em dashes or en dashes used as punctuation; no stock AI phrases (including delve, tapestry, landscape, navigate, it is worth noting, a must-read); no trailing ", making …" clauses.

## Checker

From the skill folder, or with a path to the script:

```bash
python3 skills/paperrocks/scripts/check_draft.py path/to/abstract-or-intro.md
```

The script reports `ERROR`, `WARN` and `NOTE`. It flags punctuation dashes, stock phrases, trailing participial clauses, common American spellings, and it counts remaining `[TODO]` markers. Exit code 1 means at least one error. Numeric ranges (2-3 or 2–3) and hyphenated compounds are allowed.

## Hard rules the skill will not break

- It will not invent numbers, references, quotations or results.
- It will not add an AI system, a tool, or itself as an author.
- It will not treat a missing statistic as a licence to guess. The slot stays `[TODO]`.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). See `LICENSE`.
