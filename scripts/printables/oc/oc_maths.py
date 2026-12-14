"""OC-style Mathematical Reasoning questions (bridge level, Year 3 -> Year 4).

maths_paper(s) returns 30 questions for set s (1-5). Each question is a dict:
  html    question text (may contain an inline SVG/table)
  options 5 option strings (A-E)
  ans     index of the correct option
  note    short working for the answer key
Every answer is computed here; option lists are checked to be distinct.
"""
import math
import random
from itertools import permutations, product

from balance import spread

FONT = 'font-family="Helvetica, Arial"'
NAMES = ["Mia", "Leo", "Zara", "Ben", "Ava", "Sam", "Ruby", "Noah", "Isla", "Kai", "Ella", "Tom", "Priya", "Jack", "Lily", "Omar"]


def five(correct, cands, rng, fmt=str, sort=True, step=1):
    """Correct answer + 4 distinct distractors (numeric ones topped up with near misses)."""
    if sort and isinstance(correct, int) and step == 1:
        out = spread(correct, cands, rng, 5)
        return [fmt(x) for x in out], out.index(correct)
    out = [correct]
    for c in cands:
        if c is not None and c not in out and (not isinstance(c, (int, float)) or c > 0):
            out.append(c)
        if len(out) == 5:
            break
    k = 1
    while len(out) < 5 and isinstance(correct, int):
        for c in (correct + k * step, correct - k * step, correct + 2 * k * step):
            if c > 0 and c not in out and len(out) < 5:
                out.append(c)
        k += 1
    assert len(out) == 5, (correct, cands)
    if sort and all(isinstance(x, (int, float)) for x in out):
        out.sort()
    else:
        rng.shuffle(out)
    return [fmt(x) for x in out], out.index(correct)


def money(c):
    return f"${c // 100}.{c % 100:02d}"


def hm(mins):
    h, m = divmod(mins, 60)
    return f"{h} h {m} min" if h else f"{m} min"


def clock12(mins):
    h, m = divmod(mins, 60)
    if (h, m) == (12, 0):
        return "12 noon"
    return f"{(h - 1) % 12 + 1}:{m:02d} {'am' if h < 12 else 'pm'}"


def grid_shape_svg(cells, W, H):
    c = 26
    s = [f'<svg width="{W * c + 8}" height="{H * c + 8}" viewBox="0 0 {W * c + 8} {H * c + 8}">']
    for x in range(W):
        for y in range(H):
            fill = "#9a9a9a" if (x, y) in cells else "#fff"
            s.append(f'<rect x="{4 + x * c}" y="{4 + y * c}" width="{c}" height="{c}" fill="{fill}" stroke="#999" stroke-width="1"/>')
    s.append("</svg>")
    return "".join(s)


def maths_paper(s):
    rng = random.Random(7100 + s)
    i = s - 1
    nm = lambda k: NAMES[(i * 3 + k) % len(NAMES)]
    Q = []

    def add(html, correct, cands, note="", fmt=str, sort=True, step=None):
        if step is None:
            step = 50 if fmt is money else (5 if fmt is hm else 1)
        opts, ans = five(correct, cands, rng, fmt, sort, step)
        Q.append(dict(html=html, options=opts, ans=ans, note=note))

    # 1 place value with regrouping
    th, h, tens, o = rng.randint(2, 8), rng.randint(1, 8), rng.randint(11, 18), rng.randint(1, 9)
    v = th * 1000 + h * 100 + tens * 10 + o
    add(f"Which number is <b>{th} thousands, {h} {'hundred' if h == 1 else 'hundreds'}, {tens} tens and {o} {'one' if o == 1 else 'ones'}</b>?", v,
        [int(f"{th}{h}{tens}{o}"), th * 1000 + h * 100 + (tens % 10) * 10 + o, v + 1000, v - 100, v + 90],
        f"{tens} tens = {tens * 10}; {th * 1000} + {h * 100} + {tens * 10} + {o}")

    # 2 estimation
    while True:
        a = rng.randint(3, 8) * 100 + rng.choice([-1, 1]) * rng.randint(9, 38)
        b = rng.randint(2, 6) * 100 + rng.choice([-1, 1]) * rng.randint(9, 38)
        est = round(a, -2) + round(b, -2)
        if abs(a + b - est) >= 12 and abs(a + b - est) <= 40:  # rounding each number and rounding the total agree
            break
    add(f"Which is the <b>best estimate</b> of {a} + {b}?", est, rng.sample([est + d_ for d_ in (-300, -200, -100, 100, 200, 300) if est + d_ > 100], 4), f"about {round(a, -2)} + {round(b, -2)}", step=100)

    # 3 two-group total
    c1, n1, c2, n2 = rng.randint(3, 5), rng.randint(23, 29), rng.randint(2, 3), rng.randint(21, 28)
    if n2 == n1:
        n2 -= 3
    tot = c1 * n1 + c2 * n2
    add(f"A school has <b>{c1}</b> classes with <b>{n1}</b> students each and <b>{c2}</b> classes with <b>{n2}</b> students each. How many students are there altogether?",
        tot, [c1 * n1 + n2, (c1 + c2) * n1, c1 * n1 + c2 * n1, tot + 10], f"{c1} × {n1} + {c2} × {n2} = {c1 * n1} + {c2 * n2}")

    # 4 more than / half as many
    while True:
        x, d = rng.randint(24, 48), rng.randint(8, 20)
        if (x + d) % 2 == 0:
            break
    add(f"{nm(0)} has {x} stickers. {nm(1)} has {d} more than {nm(0)}. {nm(2)} has half as many as {nm(1)}. How many stickers does {nm(2)} have?",
        (x + d) // 2, [x + d, x // 2, (x + d) // 2 + d, x // 2 + d], f"{nm(1)}: {x} + {d} = {x + d}; half = {(x + d) // 2}")

    # 5 groups + loose, shared equally
    bx, p, l, k = [(4, 10, 2, 3), (5, 8, 4, 4), (7, 8, 4, 3), (6, 6, 6, 7), (5, 9, 3, 6)][i]
    assert (bx * p + l) % k == 0
    t = bx * p + l
    add(f"There are <b>{bx} boxes</b> with <b>{p} pencils</b> in each box, and <b>{l}</b> loose pencils. All the pencils are shared equally between <b>{k}</b> children. How many pencils does each child get?",
        t // k, [t, bx * p // k if bx * p % k == 0 else t // k + 2, (bx * p) // k + l, t // k - 1, t // k + 1], f"{bx} × {p} + {l} = {t}; {t} ÷ {k}")

    # 6 division: how many needed
    n, cap = [(50, 9), (44, 6), (71, 8), (57, 6), (62, 7)][i]
    assert n % cap
    add(f"<b>{n}</b> children are going on an excursion. Each minibus can carry <b>{cap}</b> children. What is the smallest number of minibuses needed?",
        math.ceil(n / cap), [n // cap, n % cap, n // cap + 2, cap], f"{n} ÷ {cap} = {n // cap} remainder {n % cap}, so one more bus for the rest")

    # 7 balance equation
    forms = [("{a} + ☐ = {b} + {c}", lambda a, b, c: b + c - a), ("☐ − {a} = {b} + {c}", lambda a, b, c: a + b + c),
             ("{a} − ☐ = {b} − {c}", lambda a, b, c: a - b + c), ("{a} + {b} = ☐ − {c}", lambda a, b, c: a + b + c),
             ("{a} − {b} = ☐ + {c}", lambda a, b, c: a - b - c)]
    f, fn = forms[i]
    while True:
        a, b, c = rng.randint(30, 95), rng.randint(12, 45), rng.randint(6, 30)
        r = fn(a, b, c)
        if 5 <= r <= 99 and b > c:
            break
    add(f"What number goes in the box to make this true?<div class=\"big\">{f.format(a=a, b=b, c=c)}</div>", r,
        [b + c, a + b, abs(a - b), r + 10, r - 10], "both sides must be equal")

    # 8 working backwards
    m, sub = rng.choice([3, 4, 5]), rng.randint(4, 12)
    x = rng.randint(6, 14)
    res = m * x - sub
    add(f"{nm(3)} thinks of a number, multiplies it by <b>{m}</b> and then subtracts <b>{sub}</b>. The answer is <b>{res}</b>. What was the number?",
        x, [(res - sub) // m if (res - sub) % m == 0 else x + 3, res + sub, res // m, x + 2, x - 2], f"{res} + {sub} = {res + sub}; ÷ {m} = {x}")

    # 9 fraction of a quantity (the part that is NOT)
    den, num = [(4, 3), (5, 2), (3, 2), (8, 3), (6, 5)][i]
    tot = den * [8, 6, 9, 4, 5][i]
    part = tot * num // den
    add(f"<b>{num}/{den}</b> of the {tot} students in Year 3 walk to school. How many students do <b>not</b> walk to school?",
        tot - part, [part, tot // den, tot - tot // den, num * den], f"{num}/{den} of {tot} = {part}; {tot} − {part}")

    # 10 largest fraction
    sets = [["2/3", "3/5", "1/2", "5/8", "3/4"], ["4/5", "7/10", "3/4", "2/3", "5/8"], ["5/6", "7/8", "3/4", "4/5", "2/3"],
            ["3/8", "1/3", "2/5", "3/10", "1/4"], ["5/9", "1/2", "4/7", "3/5", "2/3"]]
    fr = sets[i]
    val = lambda f_: int(f_.split("/")[0]) / int(f_.split("/")[1])
    big = max(fr, key=val)
    assert len({val(x) for x in fr}) == 5
    add("Which fraction is the <b>largest</b>?", big, [x for x in fr if x != big], f"compare: {', '.join(sorted(fr, key=val, reverse=True))}", sort=False)

    # 11 money change
    items = [("a book", "a pen", "a ruler"), ("a sandwich", "a juice", "an apple"), ("a cap", "a ball", "a whistle"),
             ("a puzzle", "a card", "a sticker sheet"), ("a notebook", "a glue stick", "a pencil case")][i]
    p1, p2, p3 = rng.randrange(450, 790, 5), rng.randrange(180, 390, 5), rng.randrange(95, 260, 5)
    cost = p1 + p2 + p3
    add(f"{nm(4)} buys {items[0]} for <b>{money(p1)}</b>, {items[1]} for <b>{money(p2)}</b> and {items[2]} for <b>{money(p3)}</b>. {nm(4)} pays with a <b>$20 note</b>. How much change should {nm(4)} get?",
        2000 - cost, [cost, 2000 - p1 - p2, 2000 - cost + 100, 2000 - cost - 100], f"{money(p1)} + {money(p2)} + {money(p3)} = {money(cost)}; $20 − {money(cost)}", fmt=money)

    # 12 best value (brute force)
    single, pack, psize, need = [(120, 400, 4, 10), (90, 500, 6, 13), (150, 500, 4, 9), (80, 350, 5, 12), (110, 600, 6, 8)][i]
    best = min(k * pack + (need - k * psize) * single for k in range(0, need // psize + 1))
    allpacks = math.ceil(need / psize) * pack
    thing = ["juice boxes", "pencils", "muffins", "stickers", "tennis balls"][i]
    add(f"{thing.capitalize()} cost <b>{money(single)} each</b>, or <b>{money(pack)} for a pack of {psize}</b>. What is the <b>least</b> it can cost to buy exactly <b>{need}</b> {thing}?",
        best, [need * single, allpacks, (need // psize) * pack, best + single], f"try different numbers of packs; cheapest is {money(best)}", fmt=money)

    # 13 elapsed time across noon
    st = rng.choice([10 * 60 + 45, 9 * 60 + 50, 11 * 60 + 25, 10 * 60 + 35, 8 * 60 + 55])
    en = st + rng.randrange(150, 230, 5)
    d = en - st
    add(f"A school fair started at <b>{clock12(st)}</b> and finished at <b>{clock12(en)}</b>. How long did it go for?",
        d, [d - 60, d + 60, d + 20, d - 20], f"{clock12(st)} → {clock12(en)}", fmt=hm)

    # 14 timetable
    first, gap = rng.choice([7 * 60 + 10, 6 * 60 + 50, 7 * 60 + 25]), rng.choice([20, 25, 35, 40])
    deps = [first + gap * k for k in range(12)]
    pick = deps[rng.randint(4, 8)]
    wrong = [t_ for t_ in (pick + 5, pick - 10, pick + 15, pick - 5, pick + 10, pick + 20) if t_ not in deps]
    add(f"A bus leaves the station at <b>{clock12(first)}</b> and then every <b>{gap} minutes</b>. Which of these is one of the bus's departure times?",
        pick, wrong, f"{', '.join(clock12(t_) for t_ in deps[:9])} …", fmt=clock12)

    # 15 calendar
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    d0, start_day, target = rng.randint(1, 6), rng.randint(0, 6), rng.randint(17, 29)
    month = ["March", "May", "August", "October", "July"][i]
    ans_day = days[(start_day + target - d0) % 7]
    add(f"<b>{d0} {month}</b> is a <b>{days[start_day]}</b>. What day of the week is <b>{target} {month}</b>?",
        ans_day, [x for x in days if x != ans_day][rng.randint(0, 2):], f"{target} − {d0} = {target - d0} days later = {(target - d0) // 7} {'week' if (target - d0) // 7 == 1 else 'weeks'} + {(target - d0) % 7} {'day' if (target - d0) % 7 == 1 else 'days'}", sort=False)

    # 16 area -> perimeter
    w, hgt = [(5, 8), (6, 9), (4, 7), (4, 6), (3, 9)][i]
    area = w * hgt
    add(f"A rectangle has an <b>area of {area} square centimetres</b>. One side is <b>{w} cm</b> long. What is the <b>perimeter</b> of the rectangle?",
        2 * (w + hgt), [w + hgt, area, 2 * w + hgt, 4 * w], f"other side = {area} ÷ {w} = {hgt}; 2 × ({w} + {hgt})", fmt=lambda v_: f"{v_} cm")

    # 17 area by counting (rectangle with a corner cut out)
    W, H, cw, ch = [(8, 5, 3, 1), (6, 5, 2, 2), (7, 4, 3, 2), (7, 5, 2, 3), (8, 4, 2, 2)][i]
    cells = {(x_, y_) for x_ in range(W) for y_ in range(H)} - {(x_, y_) for x_ in range(W - cw, W) for y_ in range(ch)}
    W2, H2 = W + 1, H + 1
    add(f"Each small square is 1 square centimetre. What is the area of the shaded shape?<div class=\"fig\">{grid_shape_svg(cells, W2, H2)}</div>",
        len(cells), [W * H, len(cells) - cw, 2 * (W + H), len(cells) + ch], f"{W} × {H} = {W * H}, minus the cut-out {cw} × {ch} = {cw * ch}", fmt=lambda v_: f"{v_} cm²")
    Q[-1]["alt"] = f"[Figure: on a grid of squares, a shaded {W} × {H} rectangle with a {cw} × {ch} block cut out of its top-right corner]"

    # 18 conversion
    conv = [("A bag holds <b>2 kg</b> of flour. Dad uses <b>750 g</b>. How much flour is left?", 1250, [1750, 2750, 1350, 250], "2 kg = 2000 g; 2000 − 750", "g"),
            ("A bottle holds <b>1.5 L</b> of water. Ella drinks <b>600 mL</b>. How much water is left?", 900, [1100, 1400, 600, 2100], "1.5 L = 1500 mL; 1500 − 600", "mL"),
            ("A ribbon is <b>3 m</b> long. Zara cuts off <b>1 m 45 cm</b>. How long is the piece left?", 155, [255, 145, 165, 245], "300 cm − 145 cm", "cm"),
            ("A watermelon weighs <b>3 kg 200 g</b>. A pumpkin weighs <b>1 kg 850 g</b>. How much heavier is the watermelon?", 1350, [1450, 2350, 1250, 2150], "3200 g − 1850 g", "g"),
            ("A jug holds <b>2 L</b>. It has <b>1 L 350 mL</b> of juice in it. How much more juice is needed to fill it?", 650, [750, 1650, 350, 550], "2000 − 1350", "mL")][i]
    add(conv[0], conv[1], conv[2], conv[3], fmt=lambda v_, u=conv[4]: f"{v_} {u}")

    # 19 how many containers
    cupml, tankl = [(250, 3), (500, 6), (200, 2), (750, 6), (400, 4)][i]
    k_ = tankl * 1000 // cupml
    add(f"A jug holds <b>{cupml} mL</b>. How many full jugs of water are needed to fill a <b>{tankl} litre</b> tank?",
        k_, [tankl * 4, k_ * 2, tankl * 1000 // 100, k_ - 2], f"{tankl} L = {tankl * 1000} mL; {tankl * 1000} ÷ {cupml}")

    # 20 growing pattern
    f0, dd, nth = [(4, 3, 10), (5, 4, 8), (3, 2, 15), (6, 5, 9), (4, 2, 20)][i]
    val20 = f0 + (nth - 1) * dd
    add(f"Matchstick figures are made in a pattern. Figure 1 uses <b>{f0}</b> matchsticks, figure 2 uses <b>{f0 + dd}</b> and figure 3 uses <b>{f0 + 2 * dd}</b>. How many matchsticks does figure <b>{nth}</b> use?",
        val20, [nth * dd, f0 * nth, val20 + dd, val20 - dd], f"{f0} + {nth - 1} × {dd}")

    # 21 sequence missing term
    seqs = [([2, 5, 11, 23, None, 95], 47, "double and add 1"), ([3, 6, 12, None, 48, 96], 24, "double each time"),
            ([1, 4, 9, 16, None, 36], 25, "square numbers"), ([100, 91, 83, 76, None, 65], 70, "subtract 9, 8, 7, 6, 5"),
            ([2, 3, 5, 8, 13, None], 21, "add the two numbers before")][i]
    shown = ", ".join("___" if v_ is None else str(v_) for v_ in seqs[0])
    add(f"What is the missing number in this pattern?<div class=\"big\">{shown}</div>", seqs[1], [seqs[1] + 2, seqs[1] - 3, seqs[1] + 5, seqs[1] - 1], seqs[2])

    # 22 pictograph
    keyv = [4, 2, 5, 4, 10][i]
    cats = [["Apples", "Pears", "Plums", "Kiwi"], ["Soccer", "Tennis", "Swim", "Netball"], ["Mon", "Tue", "Wed", "Thu"],
            ["Red", "Blue", "Green", "Pink"], ["Week 1", "Week 2", "Week 3", "Week 4"]][i]
    counts = [rng.randint(2, 7) for _ in cats]
    while len(set(counts)) < 4:
        counts = [rng.randint(2, 7) for _ in cats]
    hi_, lo_ = counts.index(max(counts)), counts.index(min(counts))
    rows = "".join(f'<tr><td style="padding:2px 10px;font-weight:700">{c_}</td><td style="padding:2px 6px;font-size:15pt;letter-spacing:3px">{"●" * n_}</td></tr>' for c_, n_ in zip(cats, counts))
    title = ["Fruit sold", "Favourite sport", "Library books borrowed", "Favourite colour", "Cans collected"][i]
    diff = (counts[hi_] - counts[lo_]) * keyv
    add(f'<b>{title}</b><table style="border-collapse:collapse;margin:4px 0">{rows}</table><div>Key: ● = <b>{keyv}</b></div>How many more for <b>{cats[hi_]}</b> than for <b>{cats[lo_]}</b>?',
        diff, [counts[hi_] - counts[lo_], counts[hi_] * keyv, diff + keyv, diff - keyv], f"({counts[hi_]} − {counts[lo_]}) × {keyv}")

    # 23 table, conditional sum
    tdays = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    sold = [rng.randint(18, 45) for _ in tdays]
    lim = 30
    while sum(1 for v_ in sold if v_ > lim) not in (2, 3) or lim in sold:
        sold = [rng.randint(18, 45) for _ in tdays]
    tab = "<tr>" + "".join(f'<th style="border:1px solid #111;padding:2px 8px">{d_}</th>' for d_ in tdays) + "</tr><tr>" + "".join(f'<td style="border:1px solid #111;padding:2px 8px;text-align:center">{v_}</td>' for v_ in sold) + "</tr>"
    cs = sum(v_ for v_ in sold if v_ > lim)
    add(f'The table shows how many raffle tickets were sold each day.<table style="border-collapse:collapse;margin:6px 0">{tab}</table>What is the total number of tickets sold on the days when <b>more than {lim}</b> tickets were sold?',
        cs, [sum(sold), sum(v_ for v_ in sold if v_ < lim), max(sold) * 2, cs + min(sold)], " + ".join(str(v_) for v_ in sold if v_ > lim))

    # 24 chance
    r_, b_, g_ = [(3, 5, 2), (4, 2, 6), (5, 3, 4), (2, 6, 4), (3, 4, 5)][i]
    tot = r_ + b_ + g_
    add(f"A bag has <b>{r_} red</b>, <b>{b_} blue</b> and <b>{g_} green</b> counters. One counter is taken without looking. What is the chance that it is <b>not red</b>? (The answers are written as a fraction of <b>all</b> the counters.)",
        f"{b_ + g_}/{tot}", [f"{r_}/{tot}", f"{b_}/{tot}", f"{g_}/{tot}", f"{r_}/{b_ + g_}", f"1/{tot}"], f"{b_} + {g_} = {b_ + g_} of the {tot} counters", sort=False)

    # 25 turning
    dirs = ["North", "East", "South", "West"]
    start = rng.randint(0, 3)
    turns = [[("a quarter turn clockwise", 1), ("a half turn", 2)], [("three quarter turns clockwise", 3)],
             [("a half turn", 2), ("a quarter turn anticlockwise", -1)], [("a quarter turn anticlockwise", -1), ("a quarter turn anticlockwise", -1), ("a half turn", 2)],
             [("three quarter turns anticlockwise", -3), ("a quarter turn clockwise", 1)]][i]
    fin = dirs[(start + sum(t_[1] for t_ in turns)) % 4]
    add(f"{nm(5)} is facing <b>{dirs[start]}</b> and makes " + ", then ".join(t_[0] for t_ in turns) + f". Which way is {nm(5)} facing now?",
        fin, [d_ for d_ in dirs if d_ != fin] + ["North-East"], "follow each turn in order", sort=False)

    # 26 grid moves
    cols = "ABCDEFGH"
    sc, sr = rng.randint(1, 3), rng.randint(1, 3)
    mv = [(4, 3, -2, 0), (3, 4, 0, -1), (5, 2, -1, 1), (3, 5, -1, -2), (4, 1, -3, 4)][i]
    fc, fr_ = sc + mv[0] + mv[2], sr + mv[1] + mv[3]
    assert 0 <= fc < 8 and 1 <= fr_ <= 8
    moves = [f"{abs(mv[0])} squares right", f"{mv[1]} {'square' if mv[1] == 1 else 'squares'} up"]
    if mv[2]:
        moves.append(f"{abs(mv[2])} {'square' if abs(mv[2]) == 1 else 'squares'} {'left' if mv[2] < 0 else 'right'}")
    if mv[3]:
        moves.append(f"{abs(mv[3])} {'square' if abs(mv[3]) == 1 else 'squares'} {'down' if mv[3] < 0 else 'up'}")
    cell = lambda c_, r__: f"{cols[c_]}{r__}" if 0 <= c_ < 8 and 1 <= r__ <= 8 else None
    add(f"On a grid, the columns are labelled <b>A to H</b> (left to right) and the rows <b>1 to 8</b> (bottom to top). A robot starts at <b>{cell(sc, sr)}</b>. It moves " + ", then ".join(moves) + ". Where does it finish?",
        cell(fc, fr_), [cell(fc, fr_ + 1), cell(fc + 1, fr_), cell(fc - 1, fr_ - 1), cell(sc + mv[0], sr + mv[1]), cell(fc - 1, fr_), cell(fc, fr_ - 1), cell(fc + 1, fr_ + 1)],
        f"{cell(sc, sr)} → " + " → ".join(moves), sort=False)

    # 27 3D shapes
    poly = {3: "triangular", 4: "square", 5: "pentagonal", 6: "hexagonal", 8: "octagonal"}
    np_, nq = [(6, 4), (5, 3), (8, 4), (4, 5), (6, 3)][i]
    prop = ["edges", "vertices (corners)", "faces", "edges", "vertices (corners)"][i]
    pr = {"edges": 3 * np_, "vertices (corners)": 2 * np_, "faces": np_ + 2}[prop]
    py = {"edges": 2 * nq, "vertices (corners)": nq + 1, "faces": nq + 1}[prop]
    add(f"How many more <b>{prop}</b> does {'an' if poly[np_][0] in 'aeiou' else 'a'} <b>{poly[np_]} prism</b> have than a <b>{poly[nq]} pyramid</b>?",
        pr - py, [pr, py, pr + py, abs(np_ - nq)], f"prism {pr}, pyramid {py}")

    # 28 common multiples
    a_, b_, N = [(3, 4, 60), (2, 5, 75), (4, 6, 50), (3, 5, 80), (6, 8, 100)][i]
    l_ = a_ * b_ // math.gcd(a_, b_)
    cnt = N // l_
    add(f"How many whole numbers from 1 to <b>{N}</b> are multiples of <b>both {a_} and {b_}</b>?",
        cnt, [N // a_, N // b_, N // (a_ * b_) if a_ * b_ != l_ else cnt + 2, cnt + 1], f"multiples of {l_}: {', '.join(str(l_ * k) for k in range(1, cnt + 1))}")

    # 29 digit counting (brute force)
    spec = [("2-digit", "even", (1, 2, 3, 4), False), ("3-digit", "odd", (1, 2, 3), False), ("2-digit", "greater than 50", (2, 4, 6, 8), False),
            ("3-digit", "even", (2, 3, 5), False), ("2-digit", "odd", (1, 3, 6, 8), True)][i]
    length = 2 if spec[0] == "2-digit" else 3
    pool = product(spec[2], repeat=length) if spec[3] else permutations(spec[2], length)
    test = {"even": lambda v_: v_ % 2 == 0, "odd": lambda v_: v_ % 2 == 1, "greater than 50": lambda v_: v_ > 50}[spec[1]]
    nums = sorted({int("".join(map(str, p_))) for p_ in pool if test(int("".join(map(str, p_))))})
    rule = "Digits <b>can</b> be used more than once." if spec[3] else "Each digit can be used <b>only once</b> in a number."
    add(f"Using only the digits <b>{', '.join(map(str, spec[2]))}</b>, how many different <b>{spec[0]}</b> numbers that are <b>{spec[1]}</b> can be made? {rule}",
        len(nums), [len(nums) * 2, len(nums) + 2, len(nums) - 2, len(spec[2])], ", ".join(map(str, nums)))

    # 30 times as many
    mult, tot = [(3, 48), (4, 45), (2, 39), (5, 54), (3, 64)][i]
    small = tot // (mult + 1)
    assert small * (mult + 1) == tot
    add(f"{nm(6)} has <b>{mult} times</b> as many marbles as {nm(7)}. Together they have <b>{tot}</b> marbles. How many marbles does {nm(6)} have?",
        small * mult, [small, tot // mult if tot % mult == 0 else small * mult + mult, tot - mult, small * mult - small], f"{mult + 1} equal parts: {tot} ÷ {mult + 1} = {small}; {nm(6)} = {mult} × {small}")

    assert len(Q) == 30
    # mix the question order so each set feels different (fixed per set)
    random.Random(500 + s).shuffle(Q)
    return Q


if __name__ == "__main__":
    import re
    for s in range(1, 6):
        for k, q_ in enumerate(maths_paper(s), 1):
            print(s, k, re.sub("<[^>]+>", "", q_["html"])[:90], "|", q_["options"], "->", "ABCDE"[q_["ans"]], "|", q_["note"][:60])
