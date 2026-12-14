#!/usr/bin/env python3
"""OC-style printable practice papers: 5 sets x (Reading, Maths Reasoning, Thinking Skills).

Usage: python3 make_oc.py OUT_DIR
Writes OUT_DIR/oc-set{N}-{reading|maths|thinking}.html (render with ../topdf.mjs),
plus OUT_DIR/solve/ (question-only text for an independent check) and keys.json.
Uses ../paper.css plus the OC styles below.
"""
import json
import os
import random
import re
import sys

from oc_maths import maths_paper
from oc_reading import READING
from oc_thinking import thinking_paper

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SETS = range(1, 6)
OC_CSS = """
.lopts { display: grid; gap: 3px 22px; margin-top: 5px; grid-template-columns: auto; justify-content: start; }
.lopts.c2 { grid-template-columns: repeat(2, auto); }
.lopts.c4 { grid-template-columns: repeat(4, auto); }
.lopts.c5 { grid-template-columns: repeat(5, auto); }
.lopts.c6 { grid-template-columns: repeat(6, auto); gap: 3px 18px; }
.lopts span { display: flex; align-items: flex-start; gap: 6px; }
.lopts b { flex: 0 0 auto; display: inline-flex; width: 19px; height: 19px; border: 1.5px solid #111; border-radius: 50%; align-items: center; justify-content: center; font-size: 9pt; margin-top: 1px; }
.bank { border: 1.6px dashed #111; border-radius: 8px; padding: 6px 12px; margin: 0 0 10px; break-inside: avoid; }
.bank div { display: flex; gap: 8px; margin: 3px 0; }
.bank div b { flex: 0 0 18px; }
.gap { font-weight: 800; border-bottom: 1.5px solid #111; padding: 0 6px; }
.poem-text { white-space: pre-line; line-height: 1.55; margin: 0 0 8px; }
.extract { border: 1.3px solid #555; border-radius: 6px; padding: 6px 10px; margin: 0 0 7px; break-inside: avoid; }
.extract b.tag { display: inline-block; margin-right: 6px; }
.small-note { font-size: 10pt; color: #333; font-style: italic; margin: -2px 0 8px; }
"""


def q(n, html):
    return f'<div class="q"><div class="n">{n}</div><div class="body">{html}</div></div>'


def lopts(opts):
    plain = [re.sub("<[^>]+>", "", o) for o in opts]
    longest = max(len(p) for p in plain)
    if len(opts) == 6:
        cls = "c6"
    elif longest <= 10:
        cls = "c5" if len(opts) == 5 else "c4"
    elif longest <= 34:
        cls = "c2"
    else:
        cls = ""
    return f'<div class="lopts {cls}">' + "".join(f"<span><b>{'ABCDEF'[k]}</b><span>{o}</span></span>" for k, o in enumerate(opts)) + "</div>"


def page(title, subtitle, minutes, rules, body, key_rows, total):
    key = (f'<div class="key"><h2>Answers — {title}</h2><div class="sub">For the parent. 1 mark per question ({total} marks).</div>'
           '<table><tr><th>Q</th><th>Answer</th><th>Why / working</th></tr>'
           + "".join(f'<tr><td>{n}</td><td class="a">{a}</td><td class="note">{note}</td></tr>' for n, a, note in key_rows)
           + f'</table><div class="score"><b>Score ____ / {total}</b> &nbsp;&nbsp; Time taken ______ min &nbsp;&nbsp; (real OC test: {minutes} min)</div></div>')
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="paper.css"><style>{OC_CSS}</style></head><body>
<div class="cover"><div class="cover-top"><div><h1>{title}</h1><div class="sub">{subtitle}</div></div><div class="clock-badge">⏱ {minutes} minutes</div></div>
<div class="fields"><div>Name:</div><div>Date:</div><div>Start:</div><div>Finish:</div></div>
<ul class="rules">{"".join(f"<li>{r}</li>" for r in rules)}</ul></div>
{body}
<div class="end">⭐ End of test — check your answers! ⭐</div>
{key}
</body></html>'''


def strip(html):
    html = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
    html = html.replace("<br>", "\n").replace("</tr>", "\n").replace("</td>", " ").replace("</th>", " ")
    return re.sub("<[^>]+>", " ", html).replace("&bull;", "•").replace("&nbsp;", " ")


# ------------------------------------------------------------------ Reading
def reading(s):
    R = READING[s]
    rng = random.Random(4400 + s)
    body, rows, text = [], [], []
    n = 0

    def mcq(item):
        nonlocal n
        n += 1
        opts = list(item["opts"])
        right = opts[0]
        rng.shuffle(opts)
        a = opts.index(right)
        rows.append((n, f"{'ABCD'[a]} — {right}", item.get("note", "")))
        text.append(f"Q{n}. {strip(item['prompt'])}\n" + "\n".join(f"   {'ABCD'[k]}) {strip(o)}" for k, o in enumerate(opts)))
        return q(n, item["prompt"] + lopts(opts))

    # Part 1: story
    t, paras, qs = R["story"]
    body.append(f'<div class="part">Part 1 · Narrative &nbsp;<small>Questions 1–6</small></div><div class="small-note">Read the story, then answer the questions.</div>')
    body.append(f'<div class="passage"><h3>{t}</h3>' + "".join(f"<p>{p}</p>" for p in paras) + "</div>")
    text.append(f"=== PART 1: {t}\n" + "\n".join(strip(p) for p in paras))
    body += [mcq(x) for x in qs]

    # Part 2: cloze
    t, passage, gaps = R["cloze"]
    first = n + 1
    body.append(f'<div class="part">Part 2 · Fill the gaps &nbsp;<small>Questions {first}–{first + len(gaps) - 1}</small></div><div class="small-note">Choose the word that best fits each numbered gap.</div>')
    shown = re.sub(r"\((\d+)\) ________", lambda m: f'<span class="gap">({m.group(1)})</span>', passage)
    body.append(f'<div class="passage"><h3>{t}</h3><p>{shown}</p></div>')
    text.append(f"=== PART 2: {t} (choose the word that best fits each numbered gap)\n" + strip(passage))
    for opts0 in gaps:
        n += 1
        assert f"({n})" in passage, (s, n)
        opts = list(opts0)
        rng.shuffle(opts)
        a = opts.index(opts0[0])
        rows.append((n, f"{'ABCD'[a]} — {opts0[0]}", ""))
        text.append(f"Q{n} (gap {n}). " + "  ".join(f"{'ABCD'[k]}) {o}" for k, o in enumerate(opts)))
        body.append(q(n, f"Gap ({n})" + lopts(opts)))

    # Part 3: poem
    t, verses, qs = R["poem"]
    body.append(f'<div class="part">Part 3 · Poem &nbsp;<small>Questions {n + 1}–{n + len(qs)}</small></div><div class="small-note">Read the poem, then answer the questions.</div>')
    body.append(f'<div class="passage"><h3>{t}</h3>' + "".join(f'<div class="poem-text">{v}</div>' for v in verses) + "</div>")
    text.append(f"=== PART 3: poem — {t}\n" + "\n\n".join(verses))
    body += [mcq(x) for x in qs]

    # Part 4: missing sentences
    t, paras, sentences = R["gaps"]
    order = list(range(6))
    rng.shuffle(order)  # order[k] = which written sentence is shown as letter k
    letter_of = {orig: "ABCDEF"[k] for k, orig in enumerate(order)}
    start = n + 1
    counter = iter(range(start, start + 5))
    joined = " ".join(paras)
    markers = re.findall(r"\[(\d+)\]", joined)
    assert len(markers) == 5
    numbered = [re.sub(r"\[\d+\]", lambda m: f'<span class="gap">({next(counter)})</span>', p) for p in paras]
    body.append(f'<div class="part">Part 4 · Missing sentences &nbsp;<small>Questions {start}–{start + 4}</small></div><div class="small-note">Five sentences have been taken out of this text. Choose the sentence (A–F) that best fits each gap. There is one extra sentence you do not need.</div>')
    body.append(f'<div class="passage"><h3>{t}</h3>' + "".join(f"<p>{p}</p>" for p in numbered) + "</div>")
    body.append('<div class="bank">' + "".join(f"<div><b>{'ABCDEF'[k]}</b><span>{sentences[orig]}</span></div>" for k, orig in enumerate(order)) + "</div>")
    text.append(f"=== PART 4: {t} (five sentences removed; choose A–F for each gap; one sentence is extra)\n" + "\n".join(strip(p) for p in numbered)
                + "\nSentences:\n" + "\n".join(f"   {'ABCDEF'[k]}) {sentences[orig]}" for k, orig in enumerate(order)))
    for k in range(5):
        n += 1
        rows.append((n, f"{letter_of[k]} — {sentences[k]}", ""))
        text.append(f"Q{n} (gap {n}). Which sentence A–F?")
        body.append(q(n, f"Gap ({n})" + '<div class="lopts c6">' + "".join(f"<span><b>{L}</b></span>" for L in "ABCDEF") + "</div>"))

    # Part 5: extracts
    theme, ex, qs = R["extracts"]
    body.append(f'<div class="part">Part 5 · Four extracts &nbsp;<small>Questions {n + 1}–{n + len(qs)}</small></div><div class="small-note">Read the four extracts about <b>{theme.lower()}</b>. For each question, choose the extract (A, B, C or D).</div>')
    body.append("".join(f'<div class="extract"><b class="tag">Extract {"ABCD"[k]}</b>{e}</div>' for k, e in enumerate(ex)))
    text.append(f"=== PART 5: four extracts about {theme}\n" + "\n".join(f"Extract {'ABCD'[k]}: {e}" for k, e in enumerate(ex)))
    for prompt, a in qs:
        n += 1
        rows.append((n, f"{'ABCD'[a]}", ""))
        text.append(f"Q{n}. {prompt} (A, B, C or D)")
        body.append(q(n, prompt + lopts(["Extract A", "Extract B", "Extract C", "Extract D"])))
    keys = [r[1][0] for r in rows]
    return body, rows, text, keys


def letter_paper(qs, letters):
    body, rows, text, keys = [], [], [], []
    for n, x in enumerate(qs, 1):
        a = x["ans"]
        rows.append((n, f"{letters[a]} — {re.sub('<[^>]+>', '', x['options'][a])}", x.get("note", "")))
        body.append(q(n, x["html"] + lopts(x["options"])))
        html_txt = x["html"] if "<svg" not in x["html"] else x["html"] + " " + x.get("alt", "[figure]")
        text.append(f"Q{n}. {strip(html_txt)}\n" + "\n".join(f"   {letters[k]}) {strip(o)}" for k, o in enumerate(x["options"])))
        keys.append(letters[a])
    return body, rows, text, keys


def main():
    os.makedirs(os.path.join(OUT, "solve"), exist_ok=True)
    all_keys = {}
    for s in SETS:
        specs = [
            ("reading", "Reading", 40, "Reading: narrative, gap-fill, poem, missing sentences and extracts", reading(s),
             ["Read each text carefully. You can look back at the texts as often as you like.", "Fill in the letter circle for the best answer. Only one answer is correct.", "The real OC Reading test is 40 minutes — try to finish in time."]),
            ("maths", "Mathematical Reasoning", 40, "Maths problem solving — 5 choices for each question", letter_paper(maths_paper(s), "ABCDE"),
             ["No calculator. Use the margins for working out.", "Fill in the letter circle for the best answer. Only one answer is correct.", "Don’t spend too long on one question — come back to it at the end."]),
            ("thinking", "Thinking Skills", 30, "Critical thinking and problem solving — 4 choices for each question", letter_paper(thinking_paper(s), "ABCD"),
             ["Read every word carefully — small words like <b>only</b>, <b>must</b> and <b>not</b> matter.", "Fill in the letter circle for the best answer. Only one answer is correct.", "Use the margins to draw diagrams or lists if they help."]),
        ]
        for key, name, minutes, sub, (body, rows, text, keys), rules in specs:
            title = f"OC Practice · Set {s} · {name}"
            html = page(title, f"{sub} · bridge level (Year 3 → 4)", minutes, rules, "".join(body), rows, len(rows))
            with open(os.path.join(OUT, f"oc-set{s}-{key}.html"), "w") as f:
                f.write(html)
            with open(os.path.join(OUT, "solve", f"oc-set{s}-{key}.txt"), "w") as f:
                f.write(f"{title}\n\n" + "\n\n".join(text) + "\n")
            all_keys[f"oc-set{s}-{key}"] = "".join(keys)
            print(f"set {s} {key:8s} {len(rows)} questions  key {''.join(keys)}")
    with open(os.path.join(OUT, "keys.json"), "w") as f:
        json.dump(all_keys, f, indent=1)


if __name__ == "__main__":
    main()
