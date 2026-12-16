#!/usr/bin/env python3
"""Year 3 English practice papers 1-20 (NAPLAN-style reading & language + challenge).

Usage: python3 make_english.py OUT_DIR
Content lives in english_papers.py (1-10) and english_papers2.py (11-20); this file
only lays it out. The answer key is
built from the same data, so it always matches the questions.
"""
import os
import random
import re
import sys

from english_papers import PAPERS
from english_papers2 import PAPERS as PAPERS2

PAPERS = {**PAPERS, **PAPERS2}
ORDERED = re.compile(r"^(once|twice|three|four|\d|Firstly|Secondly|Thirdly|However)")


def balance_answers(n, P):
    """Papers 11+: move each correct option so answers are spread evenly over A-D.
    Options with a natural order (numbers, once/twice…) keep their order."""
    mcs = []
    for t, paras, qs in P["passages"]:
        mcs += [(qs, i) for i, it in enumerate(qs) if it[0] == "mc"]
    for part in ("grammar", "challenge"):
        mcs += [(P[part], i) for i, it in enumerate(P[part]) if it[0] == "mc"]
    rng = random.Random(7000 + n)
    targets = [k % 4 for k in range(len(mcs))]
    rng.shuffle(targets)
    for (lst, i), pos in zip(mcs, targets):
        kind, text, opts, ans, note = lst[i]
        if all(ORDERED.match(o) for o in opts):
            continue
        right = opts[ans]
        rest = [o for k, o in enumerate(opts) if k != ans]
        rest.insert(pos, right)
        lst[i] = (kind, text, rest, pos, note)


for _n in PAPERS2:
    balance_answers(_n, PAPERS[_n])

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
BOX = '<span class="box"></span>'
WIDE = '<span class="box wide"></span>'
LINE = '<div class="line"></div>'


def q(n, html):
    return f'<div class="q"><div class="n">{n}</div><div class="body">{html}</div></div>'


def mc(opts):
    longest = max(len(re.sub("<[^>]+>", "", o)) for o in opts)
    layout = "" if longest <= 14 else ("two" if longest <= 38 else "one")
    return f'<div class="opts {layout}">' + "".join(f"<span>{o}</span>" for o in opts) + "</div>"


def render_q(n, item):
    kind = item[0]
    if kind == "mc":
        _, text, opts, ans, note = item
        assert 0 <= ans < len(opts) and len(set(opts)) == len(opts), (n, text)
        return q(n, text + mc(opts)), opts[ans], note
    if kind == "box":
        _, text, ans, note, wide = item
        b = WIDE if wide else BOX
        return q(n, text.replace("{box}", b) if "{box}" in text else f"{text} {b}"), ans, note
    if kind == "lines":
        _, text, ans, note = item
        return q(n, text + LINE + LINE), ans, note
    if kind == "spell":
        _, sentence, right = item
        assert sentence.count("[") == 1, sentence
        return q(n, re.sub(r"\[(.+?)\]", r"<u>\1</u>", sentence) + " " + WIDE), right, ""
    raise ValueError(kind)


def passage(title, paras):
    body = "".join(p if p.startswith("<div") else f"<p>{p}</p>" for p in paras)
    return f'<div class="passage"><h3>{title}</h3>{body}</div>'


def render(n):
    P = PAPERS[n]
    title = f"Year 3 English · Practice Paper {n}"
    tight = " .q { margin-bottom: 8px; } .passage { margin-bottom: 8px; } .line { height: 8.2mm; } .opts { margin-top: 3px; }" if n >= 11 else ""
    rows, k = [], 0

    def block(items):
        nonlocal k
        html = []
        for it in items:
            k += 1
            h, a, note = render_q(k, it)
            html.append(h)
            rows.append((k, a, note))
        return "".join(html)

    reading = ""
    for t, paras, qs in P["passages"]:
        reading += passage(t, paras) + block(qs)
    r_end = k
    spelling = '<div class="tip">Each sentence has <b>one</b> word spelt wrongly. It is underlined. Write the word correctly in the box.</div>' + block(P["spelling"])
    s_end = k
    grammar = block(P["grammar"])
    g_end = k
    challenge = block(P["challenge"])
    tot = k
    parts = [("Reading", 1, r_end), ("Spelling", r_end + 1, s_end), ("Grammar", s_end + 1, g_end), ("Challenge", g_end + 1, tot)]
    key = (f'<div class="key"><h2>Answers — {title}</h2><div class="sub">For the parent. 1 mark per question ({tot} marks).</div>'
           '<table><tr><th>Q</th><th>Answer</th><th>Notes / accept</th></tr>'
           + "".join(f'<tr><td>{i}</td><td class="a">{a}</td><td class="note">{note}</td></tr>' for i, a, note in rows)
           + '</table><div class="score"><b>Score:</b> '
           + " &nbsp; ".join(f"{name} ____ / {b - a + 1}" for name, a, b in parts)
           + f' &nbsp;&nbsp; <b>Total ____ / {tot}</b> &nbsp; Time ______ min</div></div>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="paper.css"><style>.key td.a {{ width: 96mm; }}{tight}</style></head><body>
<div class="cover"><div class="cover-top"><div><h1>{title}</h1><div class="sub">NAPLAN-style reading &amp; language + English challenge</div></div><div class="clock-badge">⏱ 45 minutes</div></div>
<div class="fields"><div>Name:</div><div>Date:</div><div>Start:</div><div>Finish:</div></div>
<ul class="rules"><li>Read each text carefully before you answer. You can look back at the text.</li><li>Fill in the circle ● for the right answer, or write in the box or on the lines.</li><li>Reading about 20 minutes · Spelling &amp; grammar about 15 minutes · Challenge about 10 minutes.</li></ul></div>
<div class="part">Part A · Reading &nbsp;<small>Questions 1–{r_end}</small></div>
{reading}
<div class="part">Part B · Spelling &nbsp;<small>Questions {r_end + 1}–{s_end}</small></div>
{spelling}
<div class="part">Part C · Grammar &amp; Punctuation &nbsp;<small>Questions {s_end + 1}–{g_end}</small></div>
{grammar}
<div class="part">Part D · English Challenge &nbsp;<small>Questions {g_end + 1}–{tot} · think carefully!</small></div>
{challenge}
<div class="end">⭐ End of paper — check your answers! ⭐</div>
{key}
</body></html>'''
    with open(os.path.join(OUT, f"year3-english-paper{n}.html"), "w") as f:
        f.write(html)
    return rows


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in sorted(PAPERS):
        rows = render(n)
        mcs = [it for part in ("grammar", "challenge") for it in PAPERS[n][part] if it[0] == "mc"]
        mcs += [it for _, _, qs in PAPERS[n]["passages"] for it in qs if it[0] == "mc"]
        spread = [sum(1 for it in mcs if it[3] == i) for i in range(4)]
        print(f"paper {n}: {len(rows)} questions; correct-option positions A-D: {spread}")
