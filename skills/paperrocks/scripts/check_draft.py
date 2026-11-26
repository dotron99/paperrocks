#!/usr/bin/env python3
"""Mechanical checks for a journal-article draft (.md, .tex or .txt).

Checks house style for paperrocks: punctuation dashes, stock AI phrases,
trailing participial clauses, British spelling, and remaining [TODO] markers.
Levels: ERROR (must fix), WARN (revise or justify), NOTE (information).

Usage: python3 scripts/check_draft.py FILE [FILE ...] [--max-words 50]
Exit code 1 if any ERROR is found.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ERROR_PHRASES = {
    r"\bdelve[sd]?\b|\bdelving\b": "stock AI phrase ('delve')",
    r"\btapestry\b": "stock AI phrase ('tapestry')",
    r"\ba must-read\b|\bmust-read\b": "stock AI phrase ('a must-read')",
    r"\bit is worth noting\b": "stock AI phrase ('it is worth noting')",
    r"\bpivotal\b": "stock AI phrase ('pivotal')",
    r"\bparadigm shift\b": "stock AI phrase ('paradigm shift')",
    r"\bunlock(s|ing)? the (full )?potential\b": "stock AI phrase ('unlock the potential')",
    r"\bseamless(ly)?\b": "stock AI phrase ('seamless')",
    r"\ba myriad of\b": "stock AI phrase ('a myriad of')",
    r"\bin the realm of\b": "stock AI phrase ('in the realm of')",
    r"\bit can be seen that\b": "filler ('it can be seen that')",
    r"\bsimple yet effective\b": "cliché ('simple yet effective')",
    r"has attracted (increasing|growing|more and more|much) attention": "boilerplate opening",
    r"\bhot topic\b": "boilerplate ('hot topic')",
    r"plays an? (important|vital|key|crucial|significant) role\s*(in [^.,;]*)?[.;]": "bare 'plays an important role'",
    r"\bthis proves\b": "a single study does not 'prove'",
    r"\bsupplied\b": "workflow trace ('supplied')",
    r"\bprovided (results|evaluation|numbers|data|facts|input)\b|\bthe provided\b": "workflow trace ('provided …')",
    r"according to the (input|user|notes)\b": "workflow trace",
    r"\[(intro|abstract|relwork|method|results?|discussion)\.[a-z.\-]+\]": "move tag left in the text",
    r"\bdoes not (establish|imply|guarantee|isolate|prove)\b|\bdo not (establish|imply|isolate)\b": "disclaimer (move to the discussion)",
    r"\bremains? to be (evaluated|tested|seen|explored)\b": "disclaimer (move to the discussion)",
    r"\bone limitation\b|\blimitations? of (our|this)\b|\bour (study|method|approach|paper) (still )?(fails|is limited)\b": "limitation in the abstract or introduction",
    r"\bleave [^.]* (for|to) future work\b": "future-work disclaimer",
    r"\bour hypothesis is\b|\bwe take the view\b|\bwe conjecture\b": "core idea downgraded to a hunch",
}

# 'landscape' is often legitimate in heritage and geography. Flag only the cliché.
LANDSCAPE_CLICHE = re.compile(
    r"\b(?:the |a |this |research |changing |evolving |shifting |broader |current )?"
    r"(?:research |academic |media |digital |educational |theoretical )?"
    r"landscape(?: of| in| around)?\b"
    r"|\bin this landscape\b"
    r"|\bchanging landscape\b",
    re.I,
)
LANDSCAPE_OK = re.compile(
    r"\b(cultural|historic|historical|urban|rural|designed|protected|natural|"
    r"agricultural|industrial|sacred|visual|sound|auditory|political geography|"
    r"landscape architect|landscape painting|landscape photograph|landscape design|"
    r"landscape heritage|world heritage)\b",
    re.I,
)

# Metaphorical 'navigate' is the AI tell; wayfinding and UI navigation are fine.
NAVIGATE_CLICHE = re.compile(
    r"\bnavigat(?:e|es|ed|ing)\s+the\s+"
    r"(?:challenges?|complexit(?:y|ies)|nuances?|intricacies|tensions?|"
    r"dynamics|issues?|problems?|realit(?:y|ies)|world of|field of)\b",
    re.I,
)

WARN_PHRASES = {
    r"\bin order to\b": "'to' is usually enough",
    r"\bto the best of our knowledge\b": "only with a scoped claim",
    r"\btables? \d+ (reports|shows)\b|\btab\.\s*\d+ (reports|shows)\b": "put the claim first and cite the table",
    r"\bin our setup\b": "hedge-like phrase",
    r"\bshedding light on\b": "stock phrase ('shedding light on')",
    r"\bat the end of the day\b": "stock phrase ('at the end of the day')",
    r"\bpaving the way\b": "stock phrase ('paving the way')",
}

NOTE_PHRASES = {
    r"\b(very|extremely|outstanding)\b": "intensifier; a number or a mechanism is usually stronger",
    r"\bnovel\b": "fine if the sentence also says what is new",
    r"\bsignificant(ly)?\b": "fine with a test, effect size or CI nearby",
    r"\bthe first\b|\bfor the first time\b": "make sure the scope is stated",
    r"\bunderscoring\b|\bhighlighting the importance\b": "prefer a concrete consequence",
}

PARTICIPLE_TAIL = re.compile(
    r",\s+(?:thereby\s+)?"
    r"(?:making|enabling|extending|bringing|highlighting|underscoring|"
    r"demonstrating|paving|ensuring|facilitating|allowing|helping|"
    r"shedding|opening|leaving|giving|providing)\b"
    r"[^.;!?]*[.!?]?$",
    re.I,
)

AMERICAN = {
    r"\banaly[sz]e[sd]?\b": None,  # placeholder, filled below
}
# British preferred forms. Do not flag words that are correct in both, or proper nouns.
AMERICAN_SPELLING = [
    (re.compile(r"\banalyze[sd]?\b|\banalyzing\b", re.I), "analyse / analysing / analysed"),
    (re.compile(r"\bbehaviors?\b|\bbehavioral\b", re.I), "behaviour / behavioural"),
    (re.compile(r"\bfavor(?:s|ed|ing|able)?\b", re.I), "favour / favourable"),
    (re.compile(r"\bhonors?\b|\bhonored\b|\bhonoring\b", re.I), "honour / honoured"),
    (re.compile(r"\bcolors?\b|\bcolored\b|\bcoloring\b", re.I), "colour / coloured"),
    (re.compile(r"\borganize[sd]?\b|\borganizing\b", re.I), "organise / organising / organised"),
    (re.compile(r"\bmodelings?\b", re.I), "modelling"),
    (re.compile(r"\blabeled\b|\blabeling\b", re.I), "labelled / labelling"),
    (re.compile(r"\bdefenses?\b", re.I), "defence"),
    (re.compile(r"\bcentered\b|\bcentering\b", re.I), "centred / centring"),
    (re.compile(r"\bgeneralize[sd]?\b|\bgeneralizing\b", re.I), "generalise / generalising"),
    (re.compile(r"\binitialize[sd]?\b|\binitializing\b", re.I), "initialise / initialising"),
    (re.compile(r"\backnowledgments?\b", re.I), "acknowledgements"),
]

# En dash or em dash used as punctuation (space-padded), or a raw em dash.
EM_DASH = re.compile(r"—|–\s|\s–|---+")
# Unspaced en dash between digits, or in a compound already hyphen-like, is allowed.
RANGE_EN = re.compile(r"(?:\d–\d|[A-Za-z]–[A-Za-z])")


def strip_latex(text: str) -> str:
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = re.sub(r"\\(begin|end)\{[^}]*\}", "", text)
    text = re.sub(
        r"\\(cite[tp]?|citep|citet|ref|eqref|label|autocite|textcite)\*?(\[[^\]]*\])?\{[^}]*\}",
        " [c] ",
        text,
    )
    text = re.sub(r"\\(section|subsection|paragraph|chapter)\*?\{([^}]*)\}", r"\n# \2\n", text)
    text = re.sub(r"\\item\s*", "\n- ", text)
    text = text.replace("\\times", "×").replace("~", " ")
    # Materialise TeX dashes so later checks see them.
    text = text.replace("---", "—").replace("--", "–")
    text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?\{([^{}]*)\}", r"\2", text)
    text = re.sub(r"\\[a-zA-Z]+", "", text)
    text = text.replace("$", "").replace("{", "").replace("}", "")
    return text


def load_lines(path: str) -> list[str]:
    raw = Path(path).read_text(encoding="utf-8")
    if path.endswith(".tex"):
        raw = strip_latex(raw)
    lines = []
    in_fence = False
    for ln in raw.splitlines():
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            lines.append("")
            continue
        if in_fence or ln.strip().startswith("<!--") or ln.strip().startswith("|") or ln.strip().startswith("#"):
            lines.append("")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
            ln = re.sub(r"^\s*([-*]|\d+\.)\s+", "", ln)
        lines.append(ln)
    return lines


def sentences(lines: list[str]) -> list[tuple[str, int]]:
    text = "\n".join(lines)
    out, start = [], 0
    for m in re.finditer(r"(?<=[.!?])\s+(?=[A-Z\[])|\n\s*\n", text):
        out.append((text[start:m.start()], text.count("\n", 0, start) + 1))
        start = m.end()
    out.append((text[start:], text.count("\n", 0, start) + 1))
    return [(re.sub(r"\s+", " ", s).strip(), n) for s, n in out if s.strip()]


def front_or_body(path: str, n_lines: int) -> dict[int, str]:
    raw = Path(path).read_text(encoding="utf-8")
    kinds, cur = {}, "front"
    for i, ln in enumerate(raw.splitlines(), 1):
        h = re.match(r"^#+\s*(?:\d+\.?\s*)?(.*)", ln)
        if h:
            title = h.group(1)
            cur = "front" if re.match(r"(abstract|introduction|title)", title, re.I) else "body"
        kinds[i] = cur
    if path.endswith(".tex"):
        # A methods-only TeX file is body throughout unless it has an abstract env.
        if re.search(r"\\begin\{abstract\}|\\section\*?\{[^}]*introduction", raw, re.I):
            pass
        elif re.search(r"\\section\*?\{", raw, re.I):
            for i in kinds:
                kinds[i] = "body"
    if not kinds:
        kinds = {i: "front" for i in range(1, n_lines + 2)}
    return kinds


def dash_is_punctuation(sentence: str) -> bool:
    """True when an em dash or a spaced en dash is used as punctuation."""
    # Strip numeric or letter ranges that legitimately use an unspaced en dash.
    stripped = re.sub(r"\d–\d", "RANGE", sentence)
    stripped = re.sub(r"\b[A-Za-z][A-Za-z0-9]*–[A-Za-z][A-Za-z0-9]*\b", "COMPOUND", stripped)
    if "—" in stripped:
        return True
    if re.search(r"\s–|–\s", stripped):
        return True
    # Spaced hyphen used as a dash: "word - word"
    if re.search(r"\s-\s", stripped):
        return True
    return False


def todo_count(raw: str) -> list[str]:
    found = re.findall(r"\[TODO(?::[^\]]*)?\]|\\todo\{[^}]*\}|\\TODO\{[^}]*\}", raw, flags=re.I)
    return found


BODY_SKIP = {
    "disclaimer (move to the discussion)",
    "limitation in the abstract or introduction",
    "future-work disclaimer",
    "core idea downgraded to a hunch",
}


def check(path: str, max_words: int) -> list[tuple[str, int, str, str]]:
    lines = load_lines(path)
    raw = Path(path).read_text(encoding="utf-8")
    kinds = front_or_body(path, len(lines))
    issues: list[tuple[str, int, str, str]] = []

    todos = todo_count(raw)
    if todos:
        issues.append(("NOTE", 0, f"{len(todos)} TODO placeholder(s) remain", ""))

    # Raw-file dash check (catches TeX --- before stripping hides them poorly).
    # Per-sentence checks below are the main report.

    sents = sentences(lines)
    for s, n in sents:
        low = s.lower()
        body = kinds.get(n, "front") == "body"

        for pat, why in ERROR_PHRASES.items():
            if re.search(pat, low) and not (body and why in BODY_SKIP):
                issues.append(("ERROR", n, why, s))

        if LANDSCAPE_CLICHE.search(s) and not LANDSCAPE_OK.search(s):
            issues.append(("ERROR", n, "stock AI phrase ('landscape')", s))

        if NAVIGATE_CLICHE.search(s):
            issues.append(("ERROR", n, "stock AI phrase ('navigate the …')", s))

        clean = re.sub(r"\[TODO[^\]]*\]|\\todo\{[^}]*\}|\\TODO\{[^}]*\}", "", s)
        if dash_is_punctuation(clean):
            issues.append((
                "ERROR",
                n,
                "dash used as punctuation (no em dash or spaced en dash); "
                "use a colon, a comma, a short second sentence or parentheses",
                s,
            ))

        if re.search(r"\balthough\b[^.]*,\s*but\b", low):
            issues.append(("ERROR", n, "'although … but'", s))

        if re.search(r"\bunlike [^,]+,\s*we\b", low):
            issues.append(("WARN", n, "'Unlike X, we' compares unlike things", s))

        if PARTICIPLE_TAIL.search(s):
            issues.append((
                "WARN",
                n,
                "trailing participial clause (', making …' and the like); "
                "prefer because/while/by/which, or end the sentence",
                s,
            ))

        for pat, why in WARN_PHRASES.items():
            if re.search(pat, s, flags=re.I):
                issues.append(("WARN", n, why, s))

        for pat, why in NOTE_PHRASES.items():
            if re.search(pat, s, flags=re.I):
                issues.append(("NOTE", n, why, s))

        if not body:
            for cre, brit in AMERICAN_SPELLING:
                # Skip spelling checks inside obvious quotations.
                if cre.search(s) and not re.search(r"[“\"'].{0,40}" + cre.pattern, s):
                    issues.append(("WARN", n, f"American spelling; prefer {brit}", s))
                    break

        if len(s.split()) > max_words:
            issues.append(("WARN", n, f"long sentence ({len(s.split())} words)", s))

    # Paragraph openings (front matter only).
    paras = [p.strip() for p in "\n".join(lines).split("\n\n") if p.strip()]
    firsts = [w[0].lower() for w in (re.findall(r"[A-Za-z]+", p)[:1] for p in paras) if w]
    for w in set(firsts):
        if firsts.count(w) > 3 and w not in {"the", "a"}:
            issues.append(("WARN", 0, f"{firsts.count(w)} paragraphs start with '{w}'", ""))

    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--max-words", type=int, default=50)
    args = ap.parse_args()
    total_e = total_w = total_n = 0
    for f in args.files:
        if not Path(f).is_file():
            print(f"== {f}", file=sys.stderr)
            print("ERROR: file not found", file=sys.stderr)
            total_e += 1
            continue
        issues = check(f, args.max_words)
        print(f"== {f}")
        if not issues:
            print("OK: no issues found")
        order = {"ERROR": 0, "WARN": 1, "NOTE": 2}
        for level, n, msg, s in sorted(issues, key=lambda x: (order[x[0]], x[1])):
            loc = f"line {n:>3}" if n else "file"
            print(f"{level:5s} {loc}: {msg}")
            if s:
                print(f"           > {s[:160]}")
        total_e += sum(1 for i in issues if i[0] == "ERROR")
        total_w += sum(1 for i in issues if i[0] == "WARN")
        total_n += sum(1 for i in issues if i[0] == "NOTE")
    print(f"\n{total_e} error(s), {total_w} warning(s), {total_n} note(s)")
    return 1 if total_e else 0


if __name__ == "__main__":
    sys.exit(main())
