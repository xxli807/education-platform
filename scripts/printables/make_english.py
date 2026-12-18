#!/usr/bin/env python3
"""Year 3 English practice papers 1-20 in four rotating formats (NAPLAN skills + extension).

  papers 1, 5, 9, 13, 17   NAPLAN Reading       four texts (two longer, two short: posters, menus, poems...)
  papers 2, 6, 10, 14, 18  NAPLAN Conventions   spelling (3 styles) + grammar & punctuation
  papers 3, 7, 11, 15, 19  Mixed English        two texts with varied question styles + word work
  papers 4, 8, 12, 16, 20  Text Detective       two linked texts, compare questions + word work

Content: english_texts.py, english_reading.py, english_conventions.py, english_mixed.py.
Usage: python3 make_english.py OUT_DIR → OUT_DIR/year3-english-paperN.html (render with topdf.mjs)
"""
import json
import os
import random
import re
import sys

from english_conventions import conventions
from english_mixed import DETECTIVE, MIXED
from english_power import power
from english_reading import READING, SHORT
from english_texts import TEXTS

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
FORMATS = {1: "reading", 2: "conventions", 3: "mixed", 0: "detective"}
BOX = '<span class="box"></span>'
WIDE = '<span class="box wide"></span>'
LINE = '<div class="line"></div>'
ORDERED = re.compile(r"^(\$|\d|once|twice|up to|about \d|minus|more than|only|one|two|three|four|six)")
COMPACT_CSS = {
    0: "",
    1: ".q { margin-bottom: 8px; } .passage { margin-bottom: 8px; } .line { height: 8.2mm; } .opts { margin-top: 3px; }",
    2: "body { font-size: 12pt; } .q { margin-bottom: 6px; } .passage { margin-bottom: 6px; font-size: 11.5pt; } .line { height: 7.6mm; } .opts { margin-top: 2px; }",
    3: "body { font-size: 11.8pt; } .q { margin-bottom: 5px; } .passage { margin-bottom: 6px; font-size: 11.2pt; line-height: 1.42; } .line { height: 7.2mm; } .opts { margin-top: 2px; }",
}


def compact_level(n):
    try:
        return json.load(open(os.path.join(OUT, "compact.json"))).get(str(n), 0)
    except (OSError, ValueError):
        return 0


# ---------------------------------------------------------------- texts
def passage(key):
    title, kind, paras = SHORT[key] if key in SHORT else TEXTS[key]
    body = "".join(p if p.startswith(("<div", "<table", "<ol", "<p")) else f"<p>{p}</p>" for p in paras)
    return f'<div class="passage"><h3>{title}</h3>{body}</div>'


def title_of(key):
    return re.sub(r"<[^>]+>", "", (SHORT[key] if key in SHORT else TEXTS[key])[0]).replace("(a poem)", "").replace("(a play)", "").replace("(a comic strip)", "").strip()


# ---------------------------------------------------------------- questions
def mc_layout(opts):
    longest = max(len(re.sub("<[^>]+>", "", o)) for o in opts)
    return "" if longest <= 14 else ("two" if longest <= 36 else "one")


def balance(items, rng):
    """Spread the correct options evenly over A-D (options with a natural order keep it)."""
    mcs = [q for q in items if q["kind"] == "mc" and not all(ORDERED.match(re.sub("<[^>]+>", "", o)) for o in q["opts"])]
    targets = [k % 4 for k in range(len(mcs))]
    rng.shuffle(targets)
    for q, pos in zip(mcs, targets):
        right = q["opts"][q["ans"]]
        rest = [o for i, o in enumerate(q["opts"]) if i != q["ans"]]
        pos = min(pos, len(rest))
        rest.insert(pos, right)
        q["opts"], q["ans"] = rest, pos


def render_q(n, q, rng):
    """Returns (html, answer for the key, note)."""
    k, t = q["kind"], q["text"]
    tag = '<span class="tag">★ challenge</span> ' if q.get("ext") else ""
    wrap = lambda body: f'<div class="q"><div class="n">{n}</div><div class="body">{tag}{body}</div></div>'
    if k == "mc":
        assert 0 <= q["ans"] < len(q["opts"]) and len(set(q["opts"])) == len(q["opts"]), t
        return wrap(t + f'<div class="opts {mc_layout(q["opts"])}">' + "".join(f"<span>{o}</span>" for o in q["opts"]) + "</div>"), q["opts"][q["ans"]], q["note"]
    if k == "box":
        b = WIDE if q.get("wide") else BOX
        return wrap(t.replace("{box}", b) if "{box}" in t else f"{t} {b}"), q["answer"], q["note"]
    if k == "lines":
        return wrap(t + LINE + LINE), q["answer"], q["note"]
    if k == "spell":
        assert t.count("[") == 1, t
        return wrap(re.sub(r"\[(.+?)\]", r"<u>\1</u>", t) + " " + WIDE), q["answer"], ""
    if k == "tf":
        rows = "".join(f"<tr><td>{s}</td><td class='c'>○ True</td><td class='c'>○ False</td></tr>" for s, _ in q["statements"])
        return wrap(t + f'<table class="tf">{rows}</table>'), ", ".join("True" if b else "False" for _, b in q["statements"]), q["note"]
    if k == "seq":
        ev = q["events"]
        order = list(range(len(ev)))
        while order == sorted(order):
            rng.shuffle(order)
        rows = "".join(f"<div class='mrow'><span class='box sm'></span> {ev[i]}</div>" for i in order)
        ans = "boxes top to bottom: " + ", ".join(str(i + 1) for i in order)
        return wrap(t + f"<div style='margin-top:3px'>{rows}</div>"), ans, "order: " + " → ".join(e.rstrip(".") for e in ev)
    if k == "match":
        pairs = q["pairs"]
        order = list(range(len(pairs)))
        while order == sorted(order):
            rng.shuffle(order)
        L_ = "".join(f"<div class='mrow'><span class='box sm'></span> <b>{i + 1}</b> &nbsp;{a}</div>" for i, (a, _) in enumerate(pairs))
        R_ = "".join(f"<div class='mrow'><b>{'ABCDE'[j]}</b> &nbsp;{pairs[i][1]}</div>" for j, i in enumerate(order))
        ans = ", ".join(f"{i + 1} → {'ABCDE'[order.index(i)]}" for i in range(len(pairs)))
        return wrap(t + "<div style='font-size:10pt;color:#444'>Write the letter in the box.</div>" + f'<div class="match"><div>{L_}</div><div>{R_}</div></div>'), ans, q["note"]
    if k == "sort":
        heads = list(q["groups"])
        words = [w for h in heads for w in q["groups"][h]]
        rng.shuffle(words)
        bank = " &nbsp;·&nbsp; ".join(f"<b>{w}</b>" for w in words)
        rows = max(len(v) for v in q["groups"].values())
        table = "<tr>" + "".join(f"<th>{h}</th>" for h in heads) + "</tr>" + "".join("<tr>" + "".join('<td class="blank"></td>' for _ in heads) + "</tr>" for _ in range(rows))
        ans = "; ".join(f"{h.split(' (')[0]}: {', '.join(q['groups'][h])}" for h in heads)
        return wrap(t + f'<div class="bank">{bank}</div><table class="grid sortt">{table}</table>'), ans, q["note"]
    if k == "cloze":
        bank = list(q["bank"])
        rng.shuffle(bank)
        text = re.sub(r"\[(\d)\]", lambda m: f'<span class="gap">{m.group(1)}</span>', q["passage"])
        bank_h = " &nbsp;·&nbsp; ".join(f"<b>{w}</b>" for w in bank)
        ans = ", ".join(f"{i + 1} {a}" for i, a in enumerate(q["answers"]))
        return wrap(t + f'<div class="bank">{bank_h}</div><div class="clozet">{text}</div>'), ans, q["note"]
    if k == "neat":
        return wrap(t + f'<div class="proof">{q["raw"]}</div><div class="hw"></div><div class="hw"></div>'), q["answer"], q["note"]
    if k == "proof":
        return wrap(t + f'<div class="proof">{q["passage"]}</div>' + LINE + LINE), "Fix: " + ", ".join(q["fixes"]), q["note"]
    raise ValueError(k)


# ---------------------------------------------------------------- formats
def build(n):
    fmt = FORMATS[n % 4]
    rng = random.Random(4000 + n)
    blocks = []  # (heading or None, passage html or None, [questions])
    if fmt == "reading":
        for key, qs in READING[n]:
            blocks.append((None, passage(key), [dict(q) for q in qs]))
        sub, minutes = "NAPLAN style · Reading: four texts, read each one before its questions", 45
        rules = ["Read each text carefully, then answer its questions. You can look back at the text.", "Fill in the circle ● for the right answer, or write in the box or on the lines."]
    elif fmt == "conventions":
        a, b, c, g = conventions((n - 2) // 4)
        g = [dict(x) for x in g]
        rng.shuffle(g)
        blocks.append(("Part A · Spelling", '<div class="tip">In each sentence one word is spelt wrongly. It is underlined. Write the word correctly in the box.</div>', [dict(x) for x in a]))
        blocks.append((None, None, [dict(x) for x in b] + [dict(x) for x in c]))
        blocks.append(("Part B · Grammar &amp; Punctuation", None, g))
        sub, minutes = "NAPLAN style · Conventions of Language: spelling, grammar and punctuation", 45
        rules = ["Read every sentence carefully. Some questions ask you to write a word, others to fill in a circle ●.", "Check your spelling and your capital letters."]
    elif fmt == "mixed":
        P = MIXED[n]
        for key, qs in P["texts"]:
            blocks.append((None, passage(key), [dict(q) for q in qs]))
        lang = [dict(q) for q in P["language"]]
        core, ext = [q for q in lang if not q.get("ext")], [q for q in lang if q.get("ext")]
        for i, e in enumerate(ext):  # spread the challenges through the word work
            core.insert(min(len(core), 2 + i * 3), e)
        blocks.append(("Word work", None, core))
        sub, minutes = "Mixed English · reading with different question styles, then word work", 45
        rules = ["Some questions ask you to number events, match words, sort words, fill gaps or fix mistakes. Read each one carefully.", "The ★ questions are challenges."]
    else:
        P = DETECTIVE[n]
        (k1, q1), (k2, q2) = P["texts"]
        blocks.append((f"Text detective · {P['theme']}", passage(k1) + passage(k2), []))
        blocks.append((f"Questions about “{title_of(k1)}”", None, [dict(q) for q in q1]))
        blocks.append((f"Questions about “{title_of(k2)}”", None, [dict(q) for q in q2]))
        blocks.append(("Comparing the two texts", None, [dict(q) for q in P["compare"]]))
        lang = [dict(q) for q in P["language"]]
        core, ext = [q for q in lang if not q.get("ext")], [q for q in lang if q.get("ext")]
        for i, e in enumerate(ext):
            core.insert(min(len(core), 3 + i * 3), e)
        blocks.append(("Word work", None, core))
        sub, minutes = "Text Detective · two linked texts: read both, then answer and compare", 45
        rules = ["Read both texts first. Then answer the questions — look back at the texts as often as you like.", "The ★ questions are challenges."]
    blocks.append(("Part 2 · Word power &amp; editing &nbsp;<small>about 15 minutes · you can do it on another day</small>",
                   '<div class="tip">Vocabulary, fixing wrong words, grammar, and neat writing with punctuation. These are a little harder — take your time.</div>', power(n)))
    rules.append("<b>Part 2 (Word power &amp; editing)</b> takes about 15 more minutes. Write the last two answers in your neatest handwriting.")
    return fmt, blocks, sub, minutes, rules, rng


def render(n):
    fmt, blocks, sub, minutes, rules, rng = build(n)
    allq = [q for _, _, qs in blocks for q in qs]
    balance(allq, rng)
    title = f"Year 3 English · Practice Paper {n}"
    html, rows, k = [], [], 0
    for head, pas, qs in blocks:
        if head:
            html.append(f'<div class="part">{head}</div>')
        if pas:
            html.append(pas)
        for q in qs:
            k += 1
            h, a, note = render_q(k, q, rng)
            html.append(h)
            rows.append((k, a + (" ★" if q.get("ext") else ""), note))
    tot = k
    key = (f'<div class="key{" long" if len(rows) > 34 else ""}"><h2>Answers — {title}</h2><div class="sub">For the parent. 1 mark per question ({tot} marks). ★ = extension question.</div>'
           '<table><tr><th>Q</th><th>Answer</th><th>Notes / accept</th></tr>'
           + "".join(f'<tr><td>{i}</td><td class="a">{a}</td><td class="note">{nt}</td></tr>' for i, a, nt in rows)
           + f'</table><div class="score"><b>Score:</b> ____ / {tot} &nbsp;&nbsp; Time ______ min &nbsp;&nbsp; To practise again: Q ____________</div></div>')
    page = f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="paper.css"><style>.key td.a {{ width: 96mm; }} {COMPACT_CSS[compact_level(n)]}</style></head><body>
<div class="cover"><div class="cover-top"><div><h1>{title}</h1><div class="sub">{sub}</div></div><div class="clock-badge">⏱ {minutes} + 15 min</div></div>
<div class="fields"><div>Name:</div><div>Date:</div><div>Start:</div><div>Finish:</div></div>
<ul class="rules">{"".join(f"<li>{r}</li>" for r in rules)}</ul></div>
{"".join(html)}
<div class="end">⭐ End of paper — check your answers! ⭐</div>
{key}
</body></html>'''
    with open(os.path.join(OUT, f"year3-english-paper{n}.html"), "w") as f:
        f.write(page)
    return fmt, rows


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in range(1, 21):
        fmt, rows = render(n)
        print(f"paper {n:>2} {fmt:<11} {len(rows)} questions")
