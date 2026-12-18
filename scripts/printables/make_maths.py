#!/usr/bin/env python3
"""Year 3 Maths practice papers 1-20 in four rotating formats (NAPLAN numeracy skills + extension).

  papers 1, 5, 9, 13, 17   NAPLAN style     ~35 questions, mostly multiple choice, easier → harder
  papers 2, 6, 10, 14, 18  Mixed styles     true/false, matching, tables, ordering, explain-your-thinking
  papers 3, 7, 11, 15, 19  Maths adventure  a themed day out; word problems all about the theme
  papers 4, 8, 12, 16, 20  Speed round + problem solving + challenge

Every paper has add/subtract with regrouping, a balance equation (9 + □ = 11 + 25 style),
× and ÷, and ★ extension questions. All answers are computed (maths_skills.py, puzzles.py).

Usage: python3 make_maths.py OUT_DIR   → OUT_DIR/year3-maths-paperN.html (render with topdf.mjs)
"""
import os
import random
import re
import sys

import maths_skills as S
from figures import BOX, NAMES, colsum, mc
from puzzles import pool as puzzle_pool

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
# Tighter spacing for papers that would otherwise end with an almost empty page.
# fit_pdfs.py writes OUT/compact.json ({"paper": level}) and re-runs this script.
COMPACT_CSS = {
    0: "",
    1: ".q { margin-bottom: 8px; } .work { height: 15mm; } .fig { margin: 3px 0 1px; } .line { height: 8mm; }",
    2: "body { font-size: 12pt; } .q { margin-bottom: 6px; } .work { height: 12mm; } .fig { margin: 2px 0 0; } .line { height: 7.5mm; } .theme { margin-bottom: 6px; }",
}
COMPACT_CSS[3] = COMPACT_CSS[2]  # level 3 also drops one non-challenge question (see render)
FORMATS = {1: "naplan", 2: "mixed", 3: "adventure", 0: "speed"}

THEMES = [
    dict(title="The School Fair", intro="Today is the school fair! There are stalls, games and a cake stall. Help Class 3 with the maths.",
         items=[("cupcake", "lemonade"), ("raffle ticket", "badge")],
         add=["The cake stall sold <b>{a}</b> cupcakes in the morning and <b>{b}</b> in the afternoon. How many cupcakes were sold?",
              "<b>{a}</b> people came to the fair before lunch and <b>{b}</b> came after lunch. How many people came altogether?"],
         sub=["The fair printed <b>{a}</b> raffle tickets. <b>{b}</b> were sold. How many tickets are left?",
              "The school hoped to raise <b>${a}</b>. So far it has raised <b>${b}</b>. How many more dollars are needed?"],
         mult=[("The face-painting stall paints <b>{b}</b> faces every hour. How many faces are painted in <b>{a}</b> hours?", (3, 6), (6, 9)),
               ("Badges come in boxes of <b>{b}</b>. The school buys <b>{a}</b> boxes. How many badges is that?", (3, 9), (5, 9))],
         div=["<b>{t}</b> cupcakes are put on plates of <b>{d}</b>. How many plates are needed?",
              "<b>{t}</b> helpers are split into <b>{d}</b> equal teams. How many helpers are in each team?"],
         graph=("Stalls we visited", ["Cakes", "Games", "Books", "Plants"], "children", "How many more children visited the <b>{hi}</b> stall than the <b>{lo}</b> stall?"),
         events=["The talent show", "The tug-of-war"]),
    dict(title="Zoo Day", intro="Class 3 is spending the day at the zoo! The word problems are all about the animals and the visit.",
         items=[("zoo map", "ice block"), ("toy koala", "drink bottle")],
         add=["The zoo had <b>{a}</b> visitors on Saturday and <b>{b}</b> on Sunday. How many visitors came over the weekend?",
              "A keeper fed the seals <b>{a}</b> fish in the morning and <b>{b}</b> in the afternoon. How many fish was that?"],
         sub=["The path around the giraffes is <b>{a}</b> metres long. The class has walked <b>{b}</b> metres. How much further is it?",
              "The zoo shop had <b>{a}</b> toy koalas. <b>{b}</b> were sold. How many are left?"],
         mult=[("A kangaroo can hop <b>{b}</b> metres in one jump. How far does it go in <b>{a}</b> jumps?", (3, 9), (6, 9)),
               ("Each of the <b>{a}</b> penguins eats <b>{b}</b> fish a day. How many fish is that each day?", (3, 9), (4, 8))],
         div=["<b>{t}</b> students ride the zoo train. Each carriage holds <b>{d}</b>. How many carriages are full?",
              "A keeper shares <b>{t}</b> bananas equally between <b>{d}</b> monkeys. How many does each monkey get?"],
         graph=("Favourite zoo animal", ["Lion", "Koala", "Penguin", "Giraffe"], "children"),
         events=["The seal show", "The bird show"]),
    dict(title="Camping Trip", intro="Class 3 is going camping by the river! The word problems are all about the trip.",
         items=[("torch", "packet of marshmallows"), ("map", "water bottle")],
         add=["The bus drove <b>{a}</b> km on the first day and <b>{b}</b> km on the second day. How far did it drive?",
              "Campers collected <b>{a}</b> sticks for the fire on Friday and <b>{b}</b> on Saturday. How many sticks altogether?"],
         sub=["The bush walk is <b>{a}</b> metres long. The class has walked <b>{b}</b> metres. How far is left?",
              "The camp had <b>{a}</b> litres of water. <b>{b}</b> litres have been used. How much water is left?"],
         mult=[("There are <b>{a}</b> tents with <b>{b}</b> campers in each tent. How many campers are there?", (4, 9), (3, 6)),
               ("Each camper toasts <b>{b}</b> marshmallows. How many marshmallows do <b>{a}</b> campers toast?", (4, 9), (3, 8))],
         div=["<b>{t}</b> campers get into canoes that hold <b>{d}</b> each. How many canoes are filled?",
              "<b>{t}</b> sausages are shared equally between <b>{d}</b> tables. How many sausages go on each table?"],
         graph=("Animals we spotted", ["Birds", "Lizards", "Frogs", "Possums"], "animals", "How many more <b>{hi}</b> than <b>{lo}</b> did the class spot?"),
         events=["The night walk", "The canoe race"]),
    dict(title="Sports Carnival", intro="It’s the school sports carnival! The word problems are all about the races, teams and points.",
         items=[("sports drink", "sun hat"), ("team ribbon", "sandwich")],
         add=["Red team scored <b>{a}</b> points in the morning and <b>{b}</b> in the afternoon. What is Red team’s total?",
              "<b>{a}</b> students ran the long race and <b>{b}</b> ran the short race. How many students ran altogether?"],
         sub=["Blue team has <b>{a}</b> points. Green team has <b>{b}</b> points. How many more points does Blue team have?",
              "The school printed <b>{a}</b> ribbons. <b>{b}</b> have been given out. How many ribbons are left?"],
         mult=[("Each relay team has <b>{b}</b> runners. How many runners are in <b>{a}</b> teams?", (3, 9), (4, 6)),
               ("Each race has <b>{b}</b> runners. How many runners are in <b>{a}</b> races?", (3, 9), (5, 8))],
         div=["<b>{t}</b> students are split into <b>{d}</b> equal teams. How many students are in each team?",
              "<b>{t}</b> bottles of water are packed into crates of <b>{d}</b>. How many crates are filled?"],
         graph=("Races won by each team", ["Red", "Blue", "Green", "Yellow"], "races", "How many more races did <b>{hi}</b> team win than <b>{lo}</b> team?"),
         events=["The long jump", "The relay"]),
    dict(title="Farmers’ Market", intro="Class 3 is visiting the Saturday farmers’ market! The word problems are all about the stalls and food.",
         items=[("jar of honey", "bunch of flowers"), ("loaf of bread", "bag of apples")],
         add=["A farmer brought <b>{a}</b> eggs on Saturday and <b>{b}</b> on Sunday. How many eggs was that?",
              "The juice stall made <b>{a}</b> cups of juice before 10 am and <b>{b}</b> after 10 am. How many cups altogether?"],
         sub=["The bakery baked <b>{a}</b> bread rolls and sold <b>{b}</b>. How many rolls are left?",
              "The flower stall had <b>{a}</b> tulips. <b>{b}</b> were sold. How many tulips are left?"],
         mult=[("Strawberries come in punnets of <b>{b}</b>. How many strawberries are in <b>{a}</b> punnets?", (3, 9), (6, 12)),
               ("Each crate holds <b>{b}</b> pumpkins. How many pumpkins are in <b>{a}</b> crates?", (3, 9), (4, 9))],
         div=["<b>{t}</b> apples are packed into bags of <b>{d}</b>. How many bags are filled?",
              "<b>{t}</b> flowers are made into <b>{d}</b> equal bunches. How many flowers are in each bunch?"],
         graph=("Fruit sold", ["Apples", "Pears", "Plums", "Kiwi"], "boxes", "How many more boxes of <b>{hi}</b> were sold than boxes of <b>{lo}</b>?"),
         events=["The cooking show", "The pony ride"]),
]


# ---------------------------------------------------------------- rendering
def to_mc(q, rng):
    """Turn a short whole-number answer into a 4-option multiple-choice question (NAPLAN style)."""
    a = q["answer"]
    if q["style"] != "short" or not re.fullmatch(r"\d+", a) or not q["text"].rstrip().endswith("{box}") or SBOX_MARK in q["text"]:
        return q
    v = int(a)
    if q.get("wrong"):
        wrong = set(q["wrong"]) | {v + 1, v - 1}
    else:
        wrong = {v + 10, v - 10, v + 1, v - 1, v + 100, v - 100, v + 9, v - 9} if v >= 30 else {v + 1, v - 1, v + 2, v - 2, v + 3, v + 10}
    t = q["text"].replace("{box}", "").rstrip()
    return dict(q, style="mc", text=t, opts=S.num_opts(rng, v, wrong))


SBOX_MARK = 'min-width:18mm'  # inline boxes (balance / pattern questions) stay as write-in


def body_html(q):
    st, t = q["style"], q["text"]
    if st in ("short", "raw"):
        if "{box}" in t:
            return t.replace("{box}", BOX)
        return t if (st == "raw" or SBOX_MARK in t) else f"{t} {BOX}"
    t = t.replace("{box}", "")
    if st == "mc":
        longest = max(len(re.sub("<[^>]+>", "", o)) for o in q["opts"])
        return t + mc(q["opts"], "" if longest <= 12 else ("two" if longest <= 34 else "one"))
    if st == "tf":
        rows = "".join(f"<tr><td>{s}</td><td class='c'>○ True</td><td class='c'>○ False</td></tr>" for s, _ in q["statements"])
        return t + f'<table class="tf">{rows}</table>'
    if st == "match":
        L = "".join(f"<div class='mrow'><span class='box sm'></span> <b>{i + 1}</b> &nbsp;{x}</div>" for i, x in enumerate(q["left"]))
        R = "".join(f"<div class='mrow'><b>{'ABCD'[i]}</b> &nbsp;{x}</div>" for i, x in enumerate(q["right"]))
        return t + f'<div class="match"><div>{L}</div><div>{R}</div></div>'
    if st == "order":
        items = " &nbsp;&nbsp;&nbsp; ".join(f"<b>{x}</b>" for x in q["items"])
        boxes = " ".join('<span class="box sm2"></span>' for _ in q["items"])
        return t + f'<div class="big" style="margin:4px 0">{items}</div><div>{boxes}</div>'
    if st == "table":
        return t + f'<div class="fig">{q["table"]}</div>'
    if st == "explain":
        return t + f'<div style="margin-top:4px">Answer: {BOX}</div><div class="line"></div><div class="line"></div>'
    raise ValueError(st)


def qhtml(n, q):
    tag = '<span class="tag">★ challenge</span> ' if q.get("ext") else ""
    return f'<div class="q"><div class="n">{n}</div><div class="body">{tag}{body_html(q)}</div></div>'


# ---------------------------------------------------------------- building papers
def make_ctx(n):
    rng = random.Random(100 + n)
    order = NAMES[:]
    rng.shuffle(order)
    it = iter(order * 10)
    return {"name": lambda: next(it)}


def puzzles_for(n, k, used):
    """k extension puzzles of different kinds, never repeated across papers."""
    P = puzzle_pool()
    by_type = [P[t::6] for t in range(6)]  # working backwards, symbols, counting, legs/coins, logic, number puzzle
    rng = random.Random(500 + n)
    out = []
    for t in rng.sample(range(6), k):
        x = rng.choice([x for x in by_type[t] if x[0] not in used])
        used.add(x[0])
        out.append(S.Q("raw", x[0], x[1], x[2], ext=True))
    return out


def core_set(rng, ctx):
    """Every paper: add/subtract with regrouping, a balance equation, × and ÷."""
    return [S.add_calc(rng, ctx), S.sub_calc(rng, ctx, zero=True), S.balance(rng, ctx), S.mult_fact(rng, ctx), S.div_fact(rng, ctx)]


def naplan(n, rng, ctx, used):
    Qs = [S.place_value(rng, ctx, "words"), S.order_numbers(rng, ctx, "mc")] + core_set(rng, ctx) + [
        S.add_word(rng, ctx), S.sub_word(rng, ctx), S.mult_word(rng, ctx), S.div_word(rng, ctx), S.missing_md(rng, ctx),
        S.fraction_shaded(rng, ctx), S.fraction_of(rng, ctx), S.money_total(rng, ctx), S.money_change(rng, ctx), S.number_line_q(rng, ctx),
        S.rounding(rng, ctx), S.pattern_next(rng, ctx), S.clock_read(rng, ctx), S.elapsed(rng, ctx), S.am_pm(rng, ctx), S.units_best(rng, ctx),
        S.convert(rng, ctx), S.ruler_q(rng, ctx), S.area_grid(rng, ctx), S.shape_sides(rng, ctx), S.symmetry(rng, ctx), S.grid_map(rng, ctx),
        S.graph_q(rng, ctx), S.chance(rng, ctx), S.turns(rng, ctx) if n % 8 == 5 else S.longest(rng, ctx)]
    for i, q in enumerate(Qs):  # about two thirds multiple choice, like the real test
        if q["style"] == "short" and rng.random() < 0.55:
            Qs[i] = to_mc(q, rng)
    ext = [S.remainder_word(rng, ctx), S.perimeter(rng, ctx, "reverse")] + puzzles_for(n, 3, used)
    return [("", Qs + ext)]


def mixed(n, rng, ctx, used):
    ek = rng.sample([0, 1, 2, 3], 2)  # two different kinds of explain question
    Qs = core_set(rng, ctx) + [
        S.place_value(rng, ctx, rng.choice(["digit", "expanded", "renaming", "more"])), S.order_numbers(rng, ctx, "order"), S.times_table_grid(rng, ctx),
        S.in_out(rng, ctx), S.odd_even_tf(rng, ctx), S.fraction_compare(rng, ctx), S.fraction_line(rng, ctx), S.coins_make(rng, ctx),
        S.time_words_match(rng, ctx), S.timetable(rng, ctx), S.longest(rng, ctx), S.perimeter(rng, ctx), S.shape_tf(rng, ctx),
        S.solids_match(rng, ctx), S.pictograph(rng, ctx), S.chance_order(rng, ctx), S.explain_item(rng, ctx, ek[0]), S.add_three(rng, ctx)]
    Qs = [q for q in Qs if not q.get("ext")] + [q for q in Qs if q.get("ext")]
    head, tail = Qs[:5], Qs[5:]
    rng.shuffle(tail)
    Qs = head + tail
    ext = [S.solids_table(rng, ctx), S.explain_item(rng, ctx, ek[1])] + puzzles_for(n, 3, used)
    for e in ext:
        e["ext"] = True
    for k, e in enumerate(ext):  # spread the challenges through the second half
        Qs.insert(len(Qs) // 2 + k * 4, e)
    return [("", Qs)]


def adventure(n, rng, ctx, used):
    th = THEMES[(n - 3) // 4]
    Qs = [S.add_word(rng, ctx, th["add"][0]), S.sub_word(rng, ctx, th["sub"][0]), S.balance(rng, ctx),
          S.mult_word(rng, ctx, th["mult"][0]), S.div_word(rng, ctx, th["div"][0]), S.money_total(rng, ctx, th["items"][0]),
          S.money_change(rng, ctx, th["items"][1]), S.elapsed(rng, ctx, th["events"][0]), S.graph_q(rng, ctx, th["graph"], "more"),
          S.add_word(rng, ctx, th["add"][1]), S.sub_word(rng, ctx, th["sub"][1]), S.mult_word(rng, ctx, th["mult"][1]),
          S.div_word(rng, ctx, th["div"][1]), S.add_calc(rng, ctx), S.sub_calc(rng, ctx, zero=True), S.mult_fact(rng, ctx),
          S.fraction_of(rng, ctx), S.clock_read(rng, ctx), S.grid_map(rng, ctx), S.convert(rng, ctx), S.chance(rng, ctx), S.explain_item(rng, ctx)]
    ext = [S.remainder_word(rng, ctx), S.perimeter(rng, ctx, "reverse")] + puzzles_for(n, 2, used)
    for e in ext:
        e["ext"] = True
    return [("", Qs + ext)], th


def speed(n, rng, ctx, used):
    sp = [[S.mult_fact, S.div_fact, S.add_three, S.missing_md][k % 4](rng, ctx) for k in range(16)]
    cols = []
    for k in range(4):
        if k < 2:
            while True:
                a, b = rng.randint(236, 689), rng.randint(147, 298)
                if S.carries(a, b) >= 2 and a + b < 1000:
                    break
            cols.append(([a, b], "+", a + b))
        else:
            q = S.sub_calc(rng, ctx, zero=(k == 3))
            a, b = map(int, re.findall(r"\d+", q["text"])[:2])
            cols.append(([a, b], "−", a - b))
    ps = [S.balance(rng, ctx), S.balance(rng, ctx), S.add_word(rng, ctx), S.sub_word(rng, ctx), S.mult_word(rng, ctx), S.div_word(rng, ctx),
          S.money_change(rng, ctx), S.elapsed(rng, ctx), S.calendar_q(rng, ctx), S.area_grid(rng, ctx), S.graph_q(rng, ctx),
          S.fraction_shaded(rng, ctx), S.explain_item(rng, ctx)]
    ext = [S.remainder_word(rng, ctx)] + puzzles_for(n, 4, used)
    return [("speed", sp, cols), ("Problem solving", ps), ("★ Challenge", ext)]


# ---------------------------------------------------------------- page
def compact_level(n):
    try:
        import json
        return json.load(open(os.path.join(OUT, "compact.json"))).get(str(n), 0)
    except (OSError, ValueError):
        return 0


def render(n, used):
    fmt = FORMATS[n % 4]
    rng = random.Random(7000 + n)
    ctx = make_ctx(n)
    theme = None
    if fmt == "naplan":
        parts, minutes, sub = naplan(n, rng, ctx, used), 45, "NAPLAN style · one paper, the questions get harder as you go"
    elif fmt == "mixed":
        parts, minutes, sub = mixed(n, rng, ctx, used), 45, "Mixed question styles · true/false, matching, tables, ordering and explaining"
    elif fmt == "adventure":
        (parts, theme), minutes = adventure(n, rng, ctx, used), 40
        sub = f"Maths adventure · {theme['title']}"
    else:
        parts, minutes, sub = speed(n, rng, ctx, used), 45, "Speed round · Problem solving · Challenge"
    if compact_level(n) >= 3:  # still too long: drop the last non-challenge question
        qs = next(p[1] for p in reversed(parts) if p[0] != "speed" and any(not q.get("ext") for q in p[1]))
        idx = max(i for i, q in enumerate(qs) if not q.get("ext"))
        qs.pop(idx)
    parts.append(("Part 2 · Maths power &nbsp;<small>about 15 minutes · a little harder · you can do it on another day</small>",
                  S.maths_power(random.Random(9500 + n), ctx, n)))
    title = f"Year 3 Maths · Practice Paper {n}"
    html_q, rows, k = [], [], 0
    for part in parts:
        if part[0] == "speed":
            _, sp, cols = part
            html_q.append('<div class="part">Speed round &nbsp;<small>about 10 minutes · quick but careful</small></div><div class="speed">')
            for q in sp:
                k += 1
                t = q["text"].replace("{box}", '<span class="box sm2"></span>')
                html_q.append(f'<div class="sitem"><span class="snum">{k}</span> {t}</div>')
                rows.append((k, q["answer"], q["note"]))
            html_q.append('</div><div class="sub" style="margin:2px 0 4px">Column sums: line up the digits, carry and borrow carefully.</div><div class="warm" style="grid-template-columns:repeat(4,1fr)">')
            for nums, op, ans in cols:
                k += 1
                html_q.append(f'<div class="wcell"><div class="n wn">{k}</div>{colsum(nums, op)}</div>')
                rows.append((k, str(ans), f"check: {ans} {'−' if op == '+' else '+'} {nums[1]} = {nums[0]}"))
            html_q.append("</div>")
            continue
        name, Qs = part
        if name:
            html_q.append(f'<div class="part">{name}</div>')
        for q in Qs:
            k += 1
            html_q.append(qhtml(k, q))
            rows.append((k, q["answer"] + (" ★" if q.get("ext") else ""), q["note"]))
    tot = k
    intro = f'<div class="theme"><b>{theme["title"]}</b> — {theme["intro"]}</div>' if theme else ""
    key = (f'<div class="key{" long" if len(rows) > 34 else ""}"><h2>Answers — {title}</h2><div class="sub">For the parent. 1 mark per question ({tot} marks). ★ = extension question.</div>'
           '<table><tr><th>Q</th><th>Answer</th><th>How to get it / accept</th></tr>'
           + "".join(f'<tr><td>{q_}</td><td class="a">{a}</td><td class="note">{nt}</td></tr>' for q_, a, nt in rows)
           + f'</table><div class="score"><b>Score:</b> ____ / {tot} &nbsp;&nbsp; Time taken ______ min &nbsp;&nbsp; To practise again: Q ____________</div></div>')
    rules = {"naplan": "<li>Fill in the circle ● for multiple choice, or write in the box.</li><li>The questions get harder as you go. The ★ ones are challenges.</li>",
             "mixed": "<li>Read each question carefully: some ask you to match, put in order, fill a table or choose true/false.</li><li>“Explain” questions need a sentence or a drawing.</li>",
             "adventure": "<li>The word problems are part of the story. Read each one carefully and write the answer in the box.</li><li>The ★ ones are challenges.</li>",
             "speed": "<li><b>Speed round:</b> answer as many as you can in about 10 minutes.</li><li>Then do the problem solving and the ★ challenges.</li>"}[fmt]
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="paper.css"><style>{COMPACT_CSS[compact_level(n)]}</style></head><body>
<div class="cover"><div class="cover-top"><div><h1>{title}</h1><div class="sub">{sub}</div></div><div class="clock-badge">⏱ {minutes} + 15 min</div></div>
<div class="fields"><div>Name:</div><div>Date:</div><div>Start:</div><div>Finish:</div></div>
<ul class="rules"><li>No calculator. Use the spaces for working if it helps.</li>{rules}<li><b>Part 2 (Maths power)</b> takes about 15 more minutes: maths words, find the mistake, harder problems and neat setting out.</li></ul></div>
{intro}
{"".join(html_q)}
<div class="end">⭐ End of paper — check your answers! ⭐</div>
{key}
</body></html>'''
    with open(os.path.join(OUT, f"year3-maths-paper{n}.html"), "w") as f:
        f.write(html)
    return fmt, rows


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    used = set()
    for n in range(1, 21):
        fmt, rows = render(n, used)
        print(f"paper {n:>2} {fmt:<9} {len(rows)} questions")
