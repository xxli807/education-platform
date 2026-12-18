"""Year 3 maths question generators (NAPLAN numeracy strands + extension).

Each generator takes (rng, ctx) and returns a question dict:
  style   'short' | 'mc' | 'tf' | 'match' | 'order' | 'table' | 'explain' | 'multi'
  text    question HTML ({box} marks where an inline answer box goes, if anywhere)
  answer  the answer as shown in the key
  note    how to get it (for the parent)
  ...     style fields: opts / statements / left, right / items / table
Every answer is computed here, never typed by hand.
"""
import math
from fractions import Fraction

from figures import (SBOX, add_minutes, ampm, clock_str, clock_svg, dur, fraction_grid, graph_svg, money, number_line,
                     rect_svg, ruler_svg, shapes_svg, FONT)

STRANDS = ("number", "measurement", "geometry", "statistics")


# ---------------------------------------------------------------- option helpers
def num_opts(rng, correct, wrong, fmt=str):
    """Four options in increasing order, correct one at a random position."""
    wrong = sorted({w for w in wrong if w != correct and w >= 0})
    lo = [w for w in wrong if w < correct]
    hi = [w for w in wrong if w > correct]
    for pos in rng.sample(range(4), 4):
        if len(lo) >= pos and len(hi) >= 3 - pos:
            picks = rng.sample(lo, pos) + rng.sample(hi, 3 - pos)
            return [fmt(v) for v in sorted(picks + [correct])]
    picks = rng.sample(wrong, 3)
    return [fmt(v) for v in sorted(picks + [correct])]


def txt_opts(rng, correct, wrong, k=3):
    opts = rng.sample([w for w in dict.fromkeys(wrong) if w != correct], k) + [correct]
    rng.shuffle(opts)
    return opts


def Q(style, text, answer, note="", **kw):
    d = dict(style=style, text=text, answer=str(answer), note=note)
    d.update(kw)
    return d


def carries(a, b):
    """Number of regroupings when adding a + b in columns."""
    c, k = 0, 0
    while a or b:
        if a % 10 + b % 10 + c >= 10:
            c, k = 1, k + 1
        else:
            c = 0
        a, b = a // 10, b // 10
    return k


def borrows(a, b):
    k, br = 0, 0
    while a or b:
        if a % 10 - br < b % 10:
            k, br = k + 1, 1
        else:
            br = 0
        a, b = a // 10, b // 10
    return k


# ---------------------------------------------------------------- NUMBER: place value
def place_value(rng, ctx, kind=None):
    kind = kind or rng.choice(["words", "digit", "expanded", "renaming", "more"])
    if kind == "words":
        th, h, t, o = rng.randint(1, 9), rng.choice([0, rng.randint(1, 9)]), rng.randint(0, 9), rng.randint(1, 9)
        if h == 0 and t == 0:
            t = rng.randint(1, 9)
        v = 1000 * th + 100 * h + 10 * t + o
        words = f"{th} thousand{'s' if th > 1 else ''}, {h} hundred{'s' if h != 1 else ''}, {t} ten{'s' if t != 1 else ''} and {o} one{'s' if o != 1 else ''}"
        wrong = {int(f"{th}{t}{h}{o}"), int(f"{th}{h}{o}{t}"), int(f"{th}0{h}{t}{o}"), v + 1000, int(f"{th}{h}{t}"), int(f"{h}{th}{t}{o}")}
        return Q("mc", f"Which number is <b>{words}</b>?", v, opts=num_opts(rng, v, wrong))
    if kind == "digit":
        while True:
            v = rng.randint(1203, 9876)
            s = str(v)
            if len(set(s)) == 4 and "0" not in s:
                break
        pos = rng.randrange(4)
        d = s[pos]
        val = int(d) * 10 ** (3 - pos)
        shown = s[:pos] + f"<u><b>{d}</b></u>" + s[pos + 1:]
        return Q("short", f"What is the value of the underlined digit in <span style='font-size:15pt'>{shown}</span>? {{box}}", val,
                 f"the {d} is in the {['thousands', 'hundreds', 'tens', 'ones'][pos]} place")
    if kind == "expanded":
        th, h, t, o = rng.randint(1, 9), rng.randint(0, 9), rng.choice([0, rng.randint(1, 9)]), rng.randint(1, 9)
        parts = [x for x in (th * 1000, h * 100, t * 10, o) if x]
        rng.shuffle(parts)
        v = th * 1000 + h * 100 + t * 10 + o
        return Q("short", " + ".join(map(str, parts)) + " = {box}", v, "put each part in its place: watch for zeros" if 0 in (h, t) else "")
    if kind == "renaming":
        h, t, o = rng.randint(2, 7), rng.randint(11, 19), rng.randint(1, 9)
        v = 100 * h + 10 * t + o
        wrong = {int(f"{h}{t}{o}"), int(f"{h}{t % 10}{o}"), v + 100, v - 100, v + 10}
        return Q("mc", f"What number is <b>{h} hundreds, {t} tens and {o} ones</b>?", v, f"{t} tens = {t * 10}, so {100 * h} + {t * 10} + {o}", opts=num_opts(rng, v, wrong))
    # more / less
    v = rng.randint(1105, 8980)
    step, word = rng.choice([(10, "10 more than"), (100, "100 more than"), (-10, "10 less than"), (-100, "100 less than"), (1000, "1000 more than")])
    if step < 0 and (v // abs(step)) % 10 == 0:
        v += abs(step) * 3
    return Q("short", f"What number is <b>{word}</b> {v}? {{box}}", v + step, "")


def order_numbers(rng, ctx, style=None):
    style = style or rng.choice(["order", "mc"])
    digs = rng.sample(range(1, 10), 3) + [0]
    from itertools import permutations
    pool = sorted({int("".join(map(str, p))) for p in permutations(digs) if p[0] != 0})
    nums = rng.sample(pool, 4)
    if style == "order":
        up = rng.random() < 0.5
        ans = sorted(nums, reverse=not up)
        return Q("order", f"Write these numbers in order from <b>{'smallest to largest' if up else 'largest to smallest'}</b>.", ", ".join(map(str, ans)),
                 "compare thousands first, then hundreds…", items=[str(x) for x in nums])
    big = rng.random() < 0.5
    ans = max(nums) if big else min(nums)
    return Q("mc", f"Which number is the <b>{'largest' if big else 'smallest'}</b>?", ans, opts=[str(x) for x in nums])


# ---------------------------------------------------------------- NUMBER: add / subtract
def add_calc(rng, ctx, level=1):
    while True:
        if level == 1:
            a, b = rng.randint(136, 589), rng.randint(147, 398)
        else:
            a, b = rng.randint(1245, 4768), rng.randint(367, 2589)
        if carries(a, b) >= 2:
            break
    return Q("short", f"{a} + {b} = {{box}}", a + b, "carry into the next column")


def add_three(rng, ctx):
    while True:
        a, b, c = rng.randint(24, 68), rng.randint(27, 59), rng.randint(15, 48)
        if (a % 10 + b % 10 + c % 10) >= 10:
            break
    return Q("short", f"{a} + {b} + {c} = {{box}}", a + b + c, "add the ones first, then carry")


def sub_calc(rng, ctx, zero=None):
    zero = rng.random() < 0.5 if zero is None else zero
    while True:
        if zero:
            a = rng.choice([4, 5, 6, 7, 8, 9]) * 100 + rng.choice([0, rng.randint(1, 7)])
            b = rng.randint(128, a - 60)
            ok = b % 10 > a % 10 and b // 10 % 10 > 0
        else:
            a, b = rng.randint(512, 934), rng.randint(168, 489)
            ok = borrows(a, b) >= 1 and a - b > 60
        if ok:
            break
    return Q("short", f"{a} &minus; {b} = {{box}}", a - b, f"check: {a - b} + {b} = {a}" + (" (borrow across the zero)" if zero else ""))


ADD_WORDS = [
    "There were <b>{a}</b> people at the pool in the morning and <b>{b}</b> in the afternoon. How many people came altogether?",
    "A library has <b>{a}</b> picture books and <b>{b}</b> chapter books. How many books is that altogether?",
    "{N} scored <b>{a}</b> points in the first game and <b>{b}</b> points in the second game. What is {N}’s total?",
    "A farmer picked <b>{a}</b> apples on Monday and <b>{b}</b> apples on Tuesday. How many apples were picked?",
    "{N} walked <b>{a}</b> metres to the shop and then <b>{b}</b> metres to the park. How far did {N} walk?",
    "A school collected <b>{a}</b> cans in Term 1 and <b>{b}</b> cans in Term 2. How many cans were collected?",
    "A shop sold <b>{a}</b> ice creams on Friday and <b>{b}</b> on Saturday. How many ice creams were sold?",
    "{N} had <b>{a}</b> stickers and was given <b>{b}</b> more. How many stickers does {N} have now?",
]
SUB_WORDS = [
    "A school has <b>{a}</b> students. <b>{b}</b> of them are boys. How many are girls?",
    "{N} needs <b>{a}</b> points to win. {N} has <b>{b}</b> points. How many more points does {N} need?",
    "A plane has <b>{a}</b> seats. <b>{b}</b> people are on board. How many seats are empty?",
    "A tree is <b>{a}</b> cm tall. A bush is <b>{b}</b> cm tall. How much taller is the tree?",
    "A jar held <b>{a}</b> jelly beans. <b>{b}</b> were eaten. How many are left?",
    "{N} is reading a book with <b>{a}</b> pages and has read <b>{b}</b> pages. How many pages are left?",
    "There were <b>{a}</b> tickets for a concert. <b>{b}</b> have been sold. How many are left?",
    "What is the difference between <b>{a}</b> and <b>{b}</b>?",
]


def add_word(rng, ctx, text=None):
    while True:
        a, b = rng.randint(236, 587), rng.randint(148, 389)
        if carries(a, b) >= 2:
            break
    t = text or rng.choice(ADD_WORDS)
    return Q("short", t.format(a=a, b=b, N=ctx["name"]()) + " {box}", a + b, f"{a} + {b}")


def sub_word(rng, ctx, text=None):
    while True:
        a = rng.choice([4, 5, 6, 7, 8]) * 100 + rng.choice([0, rng.randint(1, 8)])
        b = rng.randint(118, a - 45)
        if b % 10 > a % 10 and b // 10 % 10 > 0:
            break
    t = text or rng.choice(SUB_WORDS)
    return Q("short", t.format(a=a, b=b, N=ctx["name"]()) + " {box}", a - b, f"{a} − {b}; check: {a - b} + {b} = {a}")


def balance(rng, ctx, form=None):
    """Both sides equal, e.g. 9 + □ = 11 + 25 (every add/subtract form)."""
    forms = ["a+?=b+c", "?+a=b-c", "a+b=c+?", "a-b=?+c", "?-a=b+c", "?-c=a-b", "a+b=?-c", "a-?=b+c", "a-?=b-c"]
    form = form or rng.choice(forms)
    while True:
        a, b, c = rng.randint(6, 45), rng.randint(8, 50), rng.randint(4, 30)
        big = rng.randint(52, 98)
        f = {
            "a+?=b+c": (f"{a} + {SBOX} = {b} + {c}", b + c - a),
            "?+a=b-c": (f"{SBOX} + {a} = {big} &minus; {c}", big - c - a),
            "a+b=c+?": (f"{a} + {b} = {c} + {SBOX}", a + b - c),
            "a-b=?+c": (f"{big} &minus; {b} = {SBOX} + {c}", big - b - c),
            "?-a=b+c": (f"{SBOX} &minus; {a} = {b} + {c}", a + b + c),
            "?-c=a-b": (f"{SBOX} &minus; {c} = {big} &minus; {b}", big - b + c),
            "a+b=?-c": (f"{a} + {b} = {SBOX} &minus; {c}", a + b + c),
            "a-?=b+c": (f"{big} &minus; {SBOX} = {b} + {c}", big - b - c),
            "a-?=b-c": (f"{big} &minus; {SBOX} = {b} &minus; {c}", big - b + c),
        }[form]
        html, ans = f
        if 3 <= ans <= 99 and b != c and (form != "a-?=b-c" or b > c) and (form != "?-c=a-b" or big > b):
            return Q("short", html + " &nbsp;<small>(both sides must be equal)</small>", ans, "work out the side with no box first")


# ---------------------------------------------------------------- NUMBER: multiply / divide
def mult_fact(rng, ctx, level=1):
    if level == 1:
        x, y = rng.randint(3, 9), rng.randint(4, 9)
        return Q("short", f"{x} &times; {y} = {{box}}", x * y, wrong=[x * (y + 1), x * (y - 1), (x + 1) * y, (x - 1) * y, x + y])
    x, y = rng.randint(13, 29), rng.randint(3, 6)
    if x % 10 == 0:
        x += 3
    return Q("short", f"{x} &times; {y} = {{box}}", x * y, f"{x // 10 * 10} × {y} = {x // 10 * 10 * y}, {x % 10} × {y} = {x % 10 * y}")


def div_fact(rng, ctx):
    x, y = rng.randint(3, 9), rng.randint(4, 9)
    return Q("short", f"{x * y} &divide; {x} = {{box}}", y, f"{x} × {y} = {x * y}", wrong=[y + 1, y - 1, y + 2, x * y - x])


def missing_md(rng, ctx):
    k = rng.randrange(5)
    a, b = rng.randint(3, 9), rng.randint(3, 9)
    if k == 0:
        return Q("short", f"{a} &times; {SBOX} = {a * b}", b)
    if k == 1:
        return Q("short", f"{SBOX} &divide; {a} = {b}", a * b, f"{a} × {b}")
    if k == 2:
        p = a * b
        pairs = [(x, p // x) for x in range(2, 10) if p % x == 0 and x not in (a, b) and 2 <= p // x <= 10]
        if pairs:
            x, y = rng.choice(pairs)
            return Q("short", f"{a} &times; {b} = {x} &times; {SBOX}", y, f"{a} × {b} = {p}, and {x} × {y} = {p}")
        return Q("short", f"{a} &times; {SBOX} = {a * b}", b)
    if k == 3:
        c = rng.randint(4, a * b - 2)
        return Q("short", f"{a} &times; {b} = {SBOX} + {c}", a * b - c, f"{a} × {b} = {a * b}")
    return Q("short", f"{a * b} &divide; {SBOX} = {b}", a, "")


MULT_WORDS = [
    ("A garden has <b>{a}</b> rows of carrots with <b>{b}</b> carrots in each row. How many carrots are there?", (3, 9), (4, 9)),
    ("Juice boxes come in packs of <b>{b}</b>. {N} buys <b>{a}</b> packs. How many juice boxes is that?", (3, 9), (4, 8)),
    ("A spider has 8 legs. How many legs do <b>{a}</b> spiders have?", (3, 9), (8, 8)),
    ("Chairs are set out in <b>{a}</b> rows of <b>{b}</b>. How many chairs are there?", (4, 9), (5, 9)),
    ("{N} bakes <b>{a}</b> trays of cupcakes with <b>{b}</b> on each tray. How many cupcakes is that?", (3, 7), (6, 9)),
    ("A week has 7 days. How many days are in <b>{a}</b> weeks?", (3, 9), (7, 7)),
    ("Stickers come in sheets of <b>{b}</b>. How many stickers are on <b>{a}</b> sheets?", (4, 9), (6, 9)),
]
DIV_WORDS = [
    "<b>{t}</b> stickers are shared equally between <b>{d}</b> friends. How many does each friend get?",
    "<b>{t}</b> children make teams of <b>{d}</b>. How many teams are there?",
    "<b>{t}</b> eggs are packed in cartons of <b>{d}</b>. How many cartons are filled?",
    "<b>{t}</b> chairs are set out in <b>{d}</b> equal rows. How many chairs are in each row?",
    "{N} reads <b>{t}</b> pages in <b>{d}</b> days, the same number each day. How many pages a day?",
    "<b>{t}</b> pencils are put into <b>{d}</b> equal bundles. How many pencils are in each bundle?",
]


def mult_word(rng, ctx, text=None):
    t, ra, rb = text or rng.choice(MULT_WORDS)
    a, b = rng.randint(*ra), rng.randint(*rb)
    return Q("short", t.format(a=a, b=b, N=ctx["name"]()) + " {box}", a * b, f"{a} × {b}", wrong=[a * (b + 1), a * (b - 1), a + b, (a + 1) * b, (a - 1) * b])


def div_word(rng, ctx, text=None):
    d, q_ = rng.randint(3, 9), rng.randint(4, 9)
    t = text or rng.choice(DIV_WORDS)
    return Q("short", t.format(t=d * q_, d=d, N=ctx["name"]()) + " {box}", q_, f"{d * q_} ÷ {d}", wrong=[q_ + 1, q_ - 1, q_ + 2, d * q_ - d])


def remainder_word(rng, ctx):
    """Extension: division with a remainder, decide whether to round up."""
    d = rng.choice([4, 5, 6])
    while True:
        t = rng.randint(3 * d + 1, 9 * d - 1)
        if t % d:
            break
    up = rng.random() < 0.5
    if up:
        return Q("short", f"<b>{t}</b> children are going on a trip. Each car can take <b>{d}</b> children. How many cars are needed? {{box}}",
                 t // d + 1, f"{t} ÷ {d} = {t // d} remainder {t % d}, so one more car for the last {t % d}", ext=True)
    return Q("short", f"{ctx['name']()} has <b>{t}</b> beads and makes bracelets with <b>{d}</b> beads each. How many bracelets can be finished? {{box}}",
             t // d, f"{t} ÷ {d} = {t // d} remainder {t % d}; the leftover beads can’t make a whole bracelet", ext=True)


def times_table_grid(rng, ctx):
    """Fill the blanks in a small multiplication grid (table style)."""
    rows = rng.sample(range(3, 10), 2)
    cols = rng.sample(range(2, 10), 3)
    cells = [(r, c) for r in rows for c in cols]
    blanks = set(rng.sample(range(6), 4))
    head = "<tr><th>&times;</th>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    body, ans = "", []
    for i, (r, c) in enumerate(cells):
        if i % 3 == 0:
            body += f"<tr><th>{r}</th>"
        if i in blanks:
            body += '<td class="blank"></td>'
            ans.append(f"{r}×{c}={r * c}")
        else:
            body += f"<td>{r * c}</td>"
        if i % 3 == 2:
            body += "</tr>"
    return Q("table", "Fill in the empty boxes in this multiplication grid.", "; ".join(ans), "all four needed for the mark",
             table=f'<table class="grid">{head}{body}</table>')


# ---------------------------------------------------------------- NUMBER: fractions
def fraction_shaded(rng, ctx):
    cols, rows = rng.choice([(4, 2), (3, 2), (4, 3), (5, 2), (3, 3), (6, 2), (2, 4)])
    tot = cols * rows
    sh = rng.randint(1, tot - 1)
    val = Fraction(sh, tot)
    simple = f"{val.numerator}/{val.denominator}"
    correct = simple if rng.random() < 0.5 and val.denominator != tot else f"{sh}/{tot}"
    cands = [f"{tot - sh}/{tot}", f"{sh}/{tot - sh}" if tot - sh != sh else f"{sh}/{tot + 2}", f"{sh}/{tot + 1}", f"{tot}/{sh}", f"1/{tot}", f"{sh + 1}/{tot}"]
    wrong = [c for c in dict.fromkeys(cands) if Fraction(*map(int, c.split("/"))) != val and c != correct]
    opts = rng.sample(wrong, 3) + [correct]
    rng.shuffle(opts)
    return Q("mc", 'What fraction of the shape is shaded?<div class="fig">' + fraction_grid(cols, rows, sh) + "</div>", correct,
             f"{sh} of {tot} equal parts" + (f" = {simple}" if correct == simple and simple != f"{sh}/{tot}" else ""), opts=opts)


def fraction_of(rng, ctx):
    d = rng.choice([2, 3, 4, 5, 10])
    n = 1 if d in (2, 10) or rng.random() < 0.6 else rng.randint(2, d - 1)
    tot = d * rng.randint(3, 9)
    thing = rng.choice(["apples", "stickers", "marbles", "children", "cupcakes", "cards"])
    a = tot // d * n
    return Q("short", f"What is <b>{n}/{d}</b> of {tot} {thing}? {{box}}", a, f"{tot} ÷ {d} = {tot // d}" + (f", × {n} = {a}" if n > 1 else ""),
             wrong=[tot - a, tot // d, a + d, tot * n // (d + 1) if tot * n % (d + 1) == 0 else a + 1, tot - d])


def fraction_compare(rng, ctx):
    pairs = [("1/2", "1/4"), ("1/3", "1/5"), ("3/4", "1/4"), ("2/3", "1/3"), ("1/2", "1/8"), ("3/5", "2/5"), ("1/4", "1/10")]
    big, small = rng.choice(pairs)
    tf = rng.random() < 0.5
    if tf:
        st = [(f"{big} is bigger than {small}", True), (f"{small} is bigger than {big}", False),
              ("1/2 is the same as 2/4", True), ("1/3 is bigger than 1/2", False)]
        rng.shuffle(st)
        return Q("tf", "Are these true or false? (Draw a picture if it helps.)", ", ".join("True" if b else "False" for _, b in st), "", statements=st)
    opts = txt_opts(rng, big, [small, "1/10", "1/8", "1/5", "1/6"])
    return Q("mc", "Which fraction is the <b>biggest</b>?", big, "picture each fraction of the same shape and compare", opts=opts)


def fraction_line(rng, ctx):
    k = rng.choice([1, 2, 3])
    names = {1: "1/4", 2: "1/2", 3: "3/4"}
    svg = ['<svg width="440" height="70" viewBox="0 0 440 70"><line x1="20" y1="40" x2="420" y2="40" stroke="#111" stroke-width="2"/>']
    for i in range(5):
        x = 20 + 100 * i
        s_ = 10 if i in (0, 4) else 7
        svg.append(f'<line x1="{x}" y1="{40 - s_}" x2="{x}" y2="{40 + s_}" stroke="#111" stroke-width="2"/>')
    svg.append(f'<text x="20" y="64" font-size="14" text-anchor="middle" {FONT}>0</text><text x="420" y="64" font-size="14" text-anchor="middle" {FONT}>1</text>')
    ax = 20 + 100 * k
    svg.append(f'<line x1="{ax}" y1="4" x2="{ax}" y2="24" stroke="#111" stroke-width="2.5"/><polygon points="{ax - 7},20 {ax + 7},20 {ax},31" fill="#111"/></svg>')
    opts = ["1/4", "1/2", "3/4", "1/3"]
    return Q("mc", 'What fraction is the arrow pointing to?<div class="fig">' + "".join(svg) + "</div>", names[k], "the line from 0 to 1 is cut into 4 equal parts", opts=opts)


# ---------------------------------------------------------------- NUMBER: money
def an(w):
    return ("an " if w[0] in "aeiou" else "a ") + w


ITEMS = [("pencil", "ruler"), ("juice", "apple"), ("comic", "yo-yo"), ("sandwich", "drink"), ("ball", "whistle"), ("notebook", "pen"),
         ("muffin", "milk"), ("hat", "scarf"), ("kite", "ball of string"), ("puzzle", "pencil case"), ("toy car", "balloon")]


def money_total(rng, ctx, items=None):
    it1, it2 = items or rng.choice(ITEMS)
    p1, p2 = rng.randrange(115, 395, 5), rng.randrange(120, 380, 5)
    N = ctx["name"]()
    return Q("short", f"{N} buys {an(it1)} for <b>{money(p1)}</b> and {an(it2)} for <b>{money(p2)}</b>. How much is that altogether? ${{box}}",
             money(p1 + p2), f"{money(p1)} + {money(p2)}", _cost=p1 + p2)


def money_change(rng, ctx, items=None):
    it1, it2 = items or rng.choice(ITEMS)
    p1, p2 = rng.randrange(115, 395, 5), rng.randrange(120, 380, 5)
    paid = 500 if p1 + p2 < 480 else 1000
    N = ctx["name"]()
    return Q("short", f"{N} buys {an(it1)} for <b>{money(p1)}</b> and {an(it2)} for <b>{money(p2)}</b>, and pays with a <b>${paid // 100} note</b>. How much change does {N} get? ${{box}}",
             money(paid - p1 - p2), f"{money(p1)} + {money(p2)} = {money(p1 + p2)}; ${paid // 100}.00 − {money(p1 + p2)}")


def coins_make(rng, ctx):
    from itertools import combinations_with_replacement as cwr
    coins = [5, 10, 20, 50, 100, 200]
    name = {5: "5c", 10: "10c", 20: "20c", 50: "50c", 100: "$1", 200: "$2"}
    combos = [c for c in cwr(coins, 4)]
    while True:
        correct = rng.choice(combos)
        target = sum(correct)
        wrong = [c for c in combos if sum(c) != target and abs(sum(c) - target) <= 60]
        if len(wrong) >= 6:
            break
    show = lambda c: " + ".join(name[x] for x in sorted(c, reverse=True))
    opts = txt_opts(rng, show(correct), [show(c) for c in rng.sample(wrong, 6)])
    return Q("mc", f"Which coins add up to exactly <b>{money(target) if target >= 100 else str(target) + 'c'}</b>?", show(correct), "", opts=opts)


# ---------------------------------------------------------------- NUMBER: patterns
PATTERNS = [
    (lambda a, d: [a + d * i for i in range(6)], "add {d} each time"),
    (lambda a, d: [a - d * i for i in range(6)], "subtract {d} each time"),
]


def pattern_next(rng, ctx, level=1):
    if level == 2:
        kind = rng.randrange(4)
        if kind == 0:
            s = [1, 3, 6, 10, 15, 21]
            rule = "add 2, 3, 4, 5, then 6, 7"
        elif kind == 1:
            a = rng.randint(1, 3)
            s = [a * 2 ** i for i in range(6)]
            rule = "double each time"
        elif kind == 2:
            s = [1, 1, 2, 3, 5, 8, 13, 21][:6]
            rule = "add the two numbers before"
        else:
            a = rng.randint(2, 5)
            s = [a]
            for _ in range(5):
                s.append(s[-1] * 2 - 1)
            rule = "double and take away 1"
    else:
        d = rng.choice([3, 4, 6, 7, 8, 9, 11, 25, 50])
        up = rng.random() < 0.6
        a = rng.randint(2, 40) if up else rng.randint(6 * d, 6 * d + 60)
        s = [a + d * i if up else a - d * i for i in range(6)]
        rule = f"{'add' if up else 'subtract'} {d} each time"
    shown = ", &nbsp;".join(map(str, s[:4]))
    return Q("short", f'What are the next two numbers? <div style="margin-top:4px;font-size:14pt">{shown}, &nbsp;{SBOX}, &nbsp;{SBOX}</div>',
             f"{s[4]}, {s[5]}", rule + " (both needed)", ext=level == 2)


def in_out(rng, ctx):
    op = rng.choice(["+", "×", "−"])
    k = {"+": rng.randint(6, 19), "×": rng.randint(3, 9), "−": rng.randint(3, 9)}[op]
    ins = sorted(rng.sample(range(10 if op == "−" else 2, 21), 5))
    f = {"+": lambda x: x + k, "×": lambda x: x * k, "−": lambda x: x - k}[op]
    blanks = set(rng.sample(range(5), 3))
    row1 = "<tr><th>In</th>" + "".join(f"<td>{x}</td>" for x in ins) + "</tr>"
    row2 = "<tr><th>Out</th>" + "".join('<td class="blank"></td>' if i in blanks else f"<td>{f(x)}</td>" for i, x in enumerate(ins)) + "</tr>"
    ans = ", ".join(f"{ins[i]} → {f(ins[i])}" for i in sorted(blanks))
    return Q("table", "A number machine does the <b>same thing</b> to every number. Work out the rule, then fill in the empty boxes.", ans,
             f"rule: {op} {k}", table=f'<table class="grid">{row1}{row2}</table>')


def odd_even_tf(rng, ctx):
    a, b = rng.randint(11, 49) * 2 + 1, rng.randint(11, 49) * 2 + 1
    c = rng.randint(3, 9) * 2
    st = [(f"{a} + {b} is an even number", True), (f"{c} × 5 is an odd number", False), (f"{a} is an odd number", True),
          (f"Every number in the 4 times table is even", True), (f"{c + 1} can be shared equally between 2 people", False)]
    st = rng.sample(st, 4)
    return Q("tf", "True or false?", ", ".join("True" if t else "False" for _, t in st), "odd + odd = even; any number × an even number is even", statements=st)


def rounding(rng, ctx):
    kind = rng.randrange(3)
    if kind == 0:
        v = rng.randint(101, 989)
        if v % 10 == 5 or v % 10 == 0:
            v += 2
        return Q("short", f"Round <b>{v}</b> to the nearest ten. {{box}}", round(v / 10) * 10)
    if kind == 1:
        v = rng.randint(1110, 8890)
        if v % 100 in (50, 0):
            v += 13
        return Q("short", f"Round <b>{v}</b> to the nearest hundred. {{box}}", round(v / 100) * 100)
    while True:
        a, b = rng.randint(180, 820), rng.randint(110, 480)
        est = round(a, -2) + round(b, -2)
        if round(a + b, -2) == est and 12 <= abs(a + b - est) <= 40:
            break
    return Q("mc", f"Which is the best estimate for {a} + {b}?", est, f"{round(a, -2)} + {round(b, -2)}", opts=num_opts(rng, est, [est - 200, est - 100, est + 100, est + 200]))


def number_line_q(rng, ctx):
    step = rng.choice([2, 5, 10, 20, 25, 50, 100])
    start = rng.randint(0, 40) * step
    k = rng.choice([1, 2, 3, 4, 6, 7, 8, 9])
    v = start + k * step
    return Q("short", 'What number is the arrow pointing to?<div class="fig">' + number_line(start, step, k) + "</div>{box}", v, f"each small mark is {step}",
             wrong=[v + step, v - step, start + k, v + 2 * step, start + k * step // 2 if step > 2 else v + 3 * step])


# ---------------------------------------------------------------- MEASUREMENT: time
def clock_read(rng, ctx):
    h, m = rng.randint(1, 12), rng.choice([5, 10, 20, 25, 35, 40, 50, 55, 15, 45])
    c = {clock_str(h, m), clock_str(h % 12 + 1, m), clock_str((m // 5) or 12, (h * 5) % 60), clock_str(h, (m + 30) % 60), clock_str((h - 2) % 12 + 1, m)}
    c.discard(clock_str(h, m))
    opts = rng.sample(sorted(c), 3) + [clock_str(h, m)]
    rng.shuffle(opts)
    words = f"{m} minutes past {h}" if m < 30 else f"{60 - m} minutes to {h % 12 + 1}"
    words = {15: f"quarter past {h}", 45: f"quarter to {h % 12 + 1}"}.get(m, words)
    return Q("mc", '<div style="display:flex;gap:18px;align-items:center"><div>What time does this clock show?</div><div>' + clock_svg(h, m) + "</div></div>",
             clock_str(h, m), words, opts=opts)


def time_words_match(rng, ctx):
    times = rng.sample([(3, 15), (7, 45), (10, 30), (6, 20), (11, 50), (4, 5), (9, 40), (1, 35)], 4)

    def words(h, m):
        if m == 15:
            return f"quarter past {h}"
        if m == 45:
            return f"quarter to {h % 12 + 1}"
        if m == 30:
            return f"half past {h}"
        return f"{m} minutes past {h}" if m < 30 else f"{60 - m} minutes to {h % 12 + 1}"
    left = [words(h, m) for h, m in times]
    right = [clock_str(h, m) for h, m in times]
    order = list(range(4))
    rng.shuffle(order)
    right_shown = [right[i] for i in order]
    ans = ", ".join(f"{k + 1} → {'ABCD'[order.index(k)]}" for k in range(4))
    return Q("match", "Match each time in words to the digital time. Write the letter in the box.", ans, "", left=left, right=right_shown)


def elapsed(rng, ctx, event=None):
    if event or rng.random() < 0.5:
        h, m = rng.randint(8, 16), rng.choice([10, 15, 20, 35, 40, 45, 50, 55])
        mins = rng.choice([25, 35, 45, 50, 70, 80, 95, 105])
        fh, fm = add_minutes(h, m, mins)
        ev = event or rng.choice(["A movie", "A swimming lesson", "A school concert", "A soccer match", "A bus trip", "A magic show"])
        return Q("short", f"{ev} starts at <b>{ampm(h, m)}</b> and goes for <b>{dur(mins)}</b>. What time does it finish? {{box}}", ampm(fh, fm), f"{ampm(h, m)} + {dur(mins)}")
    h1, m1 = rng.randint(8, 15), rng.choice([5, 15, 20, 35, 40, 50])
    mins = rng.choice([35, 45, 55, 75, 85, 95, 110])
    h2, m2 = add_minutes(h1, m1, mins)
    N = ctx["name"]()
    return Q("short", f"{N} started reading at <b>{ampm(h1, m1)}</b> and stopped at <b>{ampm(h2, m2)}</b>. How long did {N} read for? {{box}}", dur(mins), f"{mins} minutes")


def am_pm(rng, ctx):
    acts = [("eat breakfast", "7:30 am", ["7:30 pm", "2:00 pm", "11:00 pm"]), ("go to bed", "8:00 pm", ["8:00 am", "1:00 pm", "10:00 am"]),
            ("eat lunch at school", "12:30 pm", ["12:30 am", "7:00 am", "9:00 pm"]), ("walk to school", "8:30 am", ["8:30 pm", "11:00 pm", "3:00 am"]),
            ("eat dinner", "6:00 pm", ["6:00 am", "10:00 am", "2:00 am"])]
    act, t, wrong = rng.choice(acts)
    return Q("mc", f"What is the most likely time for a Year 3 child to <b>{act}</b>?", t, "am = morning (midnight to noon), pm = afternoon and evening", opts=txt_opts(rng, t, wrong))


def calendar_q(rng, ctx):
    months = [("March", 31), ("April", 30), ("May", 31), ("June", 30), ("August", 31), ("September", 30)]
    i = rng.randrange(len(months))
    mon, days = months[i]
    nxt = ["April", "May", "June", "July", "September", "October"][i]
    add_ = rng.choice([7, 10, 14])
    d = rng.randint(days - add_ + 2, days - 1)
    nd = d + add_
    ans = f"{nd} {mon}" if nd <= days else f"{nd - days} {nxt}"
    return Q("short", f"Today is <b>{d} {mon}</b>. What will the date be in <b>{add_} days</b>? <small>({mon} has {days} days.)</small> {{box}}", ans, f"{days - d} days to the end of {mon}, then {add_ - (days - d)} more" if nd > days else "")


def timetable(rng, ctx):
    start = rng.choice([(7, 45), (8, 10), (8, 25), (9, 5)])
    gaps = [rng.choice([12, 15, 18, 20, 25]) for _ in range(3)]
    stops = ["Hill St", "Library", "Park", "School"]
    times = [start]
    for g in gaps:
        times.append(add_minutes(*times[-1], g))
    rows = "".join(f"<tr><td>{s}</td><td>{ampm(*t)}</td></tr>" for s, t in zip(stops, times))
    a, b = sorted(rng.sample(range(4), 2))
    mins = (times[b][0] * 60 + times[b][1]) - (times[a][0] * 60 + times[a][1])
    return Q("short", f'<div style="display:flex;gap:18px;align-items:flex-start"><div>This is a bus timetable.<br><br>How long does the bus take to go from <b>{stops[a]}</b> to <b>{stops[b]}</b>? {{box}}</div>'
             f'<table class="grid small"><tr><th>Stop</th><th>Time</th></tr>{rows}</table></div>', dur(mins), f"{ampm(*times[a])} to {ampm(*times[b])}")


# ---------------------------------------------------------------- MEASUREMENT: length, mass, capacity, area
def units_best(rng, ctx):
    qs = [("how much water a bathtub holds", "litres", ["kilograms", "centimetres", "metres"]),
          ("the length of a swimming pool", "metres", ["millilitres", "kilograms", "grams"]),
          ("how heavy a dog is", "kilograms", ["litres", "centimetres", "millilitres"]),
          ("the length of a pencil", "centimetres", ["kilometres", "litres", "kilograms"]),
          ("how much medicine is in a spoon", "millilitres", ["metres", "kilograms", "litres"]),
          ("how heavy a feather is", "grams", ["kilograms", "metres", "litres"])]
    what, ans, wrong = rng.choice(qs)
    return Q("mc", f"Which unit is best for measuring <b>{what}</b>?", ans, opts=txt_opts(rng, ans, wrong))


def convert(rng, ctx):
    kind = rng.randrange(5)
    if kind == 0:
        m = rng.randint(2, 9)
        return Q("short", f"{m} metres = {{box}} centimetres", m * 100, "1 m = 100 cm")
    if kind == 1:
        k = rng.randint(2, 5)
        g = rng.choice([250, 400, 650, 800])
        return Q("short", f"A bag of flour weighs {k} kg. {g} g is used. How many grams are left? {{box}} g", k * 1000 - g, f"{k} kg = {k * 1000} g; {k * 1000} − {g}")
    if kind == 2:
        ml = rng.choice([250, 200, 500])
        L = rng.randint(1, 3)
        return Q("short", f"A jug holds {L} litre{'s' if L > 1 else ''}. How many {ml} mL cups can it fill? {{box}}", L * 1000 // ml, f"1 L = 1000 mL; {L * 1000} ÷ {ml}")
    if kind == 3:
        h = rng.randint(2, 4)
        x = rng.choice([15, 30, 45])
        return Q("short", f"How many minutes are in {h} hours and {x} minutes? {{box}}", h * 60 + x, f"{h} × 60 = {h * 60}, + {x}")
    a, b = rng.randint(112, 148), rng.randint(9, 28)
    N = ctx["name"]()
    return Q("short", f"{N} is {a} cm tall. {N}’s little brother is {b} cm shorter. How tall is the brother? {{box}} cm", a - b, f"{a} − {b}")


def longest(rng, ctx):
    base = rng.choice([1, 2])
    opts = [f"{base} m", f"{base * 100 - 10} cm", f"{base} m {rng.choice([15, 20, 30])} cm", f"{base * 100 + 5} cm"]
    vals = [base * 100, base * 100 - 10, base * 100 + int(opts[2].split()[2]), base * 100 + 5]
    big = opts[vals.index(max(vals))]
    rng.shuffle(opts)
    return Q("mc", "Which is the <b>longest</b>?", big, "change them all to centimetres", opts=opts)


def ruler_q(rng, ctx):
    a = rng.randint(1, 4)
    b = rng.randint(a + 3, 10)
    return Q("short", 'How long is the grey bar?<div class="fig">' + ruler_svg(a, b) + "</div>{box} cm", f"{b - a} cm", f"it starts at {a}, not 0: {b} − {a}")


def perimeter(rng, ctx, kind=None):
    w, h = rng.randint(4, 9), rng.randint(2, 6)
    if w == h:
        w += 1
    kind = kind or rng.choice(["figure", "reverse"])
    if kind == "figure":
        return Q("short", 'What is the perimeter (distance all the way around) of this rectangle?<div class="fig">' + rect_svg(w * 18, h * 18, f"{w} cm", f"{h} cm") + "</div>{box} cm",
                 f"{2 * (w + h)} cm", f"{w} + {h} + {w} + {h}")
    p = 2 * (w + h)
    return Q("short", f"A rectangle has a perimeter of <b>{p} cm</b>. Its long sides are <b>{max(w, h)} cm</b> each. How long is each short side? {{box}} cm",
             f"{min(w, h)} cm", f"{p} − {max(w, h)} − {max(w, h)} = {2 * min(w, h)}, ÷ 2", ext=True)


def area_grid(rng, ctx):
    """Count squares of an L-shape or rectangle on a grid."""
    W, H = 7, 5
    w1, h1 = rng.randint(3, 6), rng.randint(2, 4)
    cells = {(x, y) for x in range(w1) for y in range(h1)}
    if rng.random() < 0.6:
        w2, h2 = rng.randint(1, w1 - 1), rng.randint(1, H - h1)
        cells |= {(x, h1 + y) for x in range(w2) for y in range(h2)}
    c = 26
    s = [f'<svg width="{W * c + 8}" height="{H * c + 8}" viewBox="0 0 {W * c + 8} {H * c + 8}">']
    for x in range(W):
        for y in range(H):
            fill = "#9a9a9a" if (x, H - 1 - y) in cells else "#fff"
            s.append(f'<rect x="{4 + x * c}" y="{4 + y * c}" width="{c}" height="{c}" fill="{fill}" stroke="#666" stroke-width="1"/>')
    s.append("</svg>")
    return Q("short", 'Each small square is <b>1 square centimetre</b>. What is the area of the grey shape?<div class="fig">' + "".join(s) + "</div>{box} square cm",
             f"{len(cells)} square cm", "count the grey squares")


# ---------------------------------------------------------------- GEOMETRY
SHAPE_NAMES = {3: "triangle", 4: "square", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon"}


def shape_sides(rng, ctx):
    target = rng.choice([5, 6, 8])
    kinds = rng.sample([k for k in [3, 4, 5, 6, 7, 8] if k != target], 3) + [target]
    rng.shuffle(kinds)
    letter = "ABCD"[kinds.index(target)]
    return Q("mc", f"Which shape has exactly <b>{target}</b> sides?<div class=\"fig\">" + shapes_svg(kinds) + "</div>", letter,
             ", ".join(f"{l} {SHAPE_NAMES[k]}" for l, k in zip("ABCD", kinds)), opts=list("ABCD"))


def shape_tf(rng, ctx):
    st = [("A square has 4 equal sides.", True), ("A triangle has 4 corners.", False), ("A hexagon has 6 sides.", True),
          ("A rectangle has 4 right angles.", True), ("A circle has 1 corner.", False), ("A pentagon has 5 corners.", True),
          ("An octagon has 6 sides.", False), ("All triangles have a right angle.", False)]
    st = rng.sample(st, 4)
    return Q("tf", "Are these sentences about shapes true or false?", ", ".join("True" if t else "False" for _, t in st), "", statements=st)


SOLIDS = {"cube": (6, 12, 8), "square pyramid": (5, 8, 5), "triangular prism": (5, 9, 6), "rectangular prism": (6, 12, 8), "triangular pyramid": (4, 6, 4)}


def solids_table(rng, ctx):
    names = rng.sample(list(SOLIDS), 3)
    blanks = set(rng.sample(range(9), 4))
    head = "<tr><th>Object</th><th>Faces</th><th>Edges</th><th>Vertices (corners)</th></tr>"
    body, ans, i = "", [], 0
    for nm in names:
        body += f"<tr><th>{nm}</th>"
        for j, v in enumerate(SOLIDS[nm]):
            if i in blanks:
                body += '<td class="blank"></td>'
                ans.append(f"{nm} {['faces', 'edges', 'vertices'][j]} {v}")
            else:
                body += f"<td>{v}</td>"
            i += 1
        body += "</tr>"
    return Q("table", "Fill in the missing numbers. (Imagine or sketch each object.)", "; ".join(ans), "", table=f'<table class="grid">{head}{body}</table>', ext=True)


def solids_match(rng, ctx):
    pairs = [("a dice", "cube"), ("a tin of beans", "cylinder"), ("a basketball", "sphere"), ("a party hat", "cone"),
             ("a cereal box", "rectangular prism"), ("a tent", "triangular prism")]
    pick = rng.sample(pairs, 4)
    left = [a for a, _ in pick]
    right = [b for _, b in pick]
    order = list(range(4))
    rng.shuffle(order)
    shown = [right[i] for i in order]
    return Q("match", "Match each everyday object to its 3D shape. Write the letter in the box.", ", ".join(f"{k + 1} → {'ABCD'[order.index(k)]}" for k in range(4)),
             ", ".join(f"{a} = {b}" for a, b in pick), left=left, right=shown)


def symmetry(rng, ctx):
    yes = list("AHMTUVWXYO")
    no = list("FGJLNPRSZQ")
    if rng.random() < 0.5:
        c = rng.choice(yes)
        opts = rng.sample(no, 3) + [c]
        rng.shuffle(opts)
        return Q("mc", "Which letter has a <b>line of symmetry</b> (it can be folded so both halves match)?", c, "", opts=opts)
    c = rng.choice(no)
    opts = rng.sample(yes, 3) + [c]
    rng.shuffle(opts)
    return Q("mc", "Which letter has <b>no</b> line of symmetry?", c, "", opts=opts)


def grid_map(rng, ctx):
    cols, rows = "ABCDE", 5
    things = rng.sample([("tree", "T"), ("house", "H"), ("pond", "P"), ("swing", "S"), ("car", "C"), ("dog", "D")], 4)
    spots = rng.sample([(c, r) for c in range(5) for r in range(5)], 4)
    c_ = 34
    s = [f'<svg width="{6 * c_ + 10}" height="{6 * c_ + 10}" viewBox="0 0 {6 * c_ + 10} {6 * c_ + 10}">']
    for i in range(6):
        s.append(f'<line x1="{c_}" y1="{i * c_}" x2="{6 * c_}" y2="{i * c_}" stroke="#666"/><line x1="{c_ + i * c_}" y1="0" x2="{c_ + i * c_}" y2="{5 * c_}" stroke="#666"/>')
    for i, L in enumerate(cols):
        s.append(f'<text x="{c_ + i * c_ + c_ / 2}" y="{5 * c_ + 22}" font-size="14" font-weight="700" text-anchor="middle" {FONT}>{L}</text>')
    for r in range(rows):
        s.append(f'<text x="{c_ / 2}" y="{(4 - r) * c_ + 22}" font-size="14" font-weight="700" text-anchor="middle" {FONT}>{r + 1}</text>')
    for (nm, ch), (cx, r) in zip(things, spots):
        s.append(f'<text x="{c_ + cx * c_ + c_ / 2}" y="{(4 - r) * c_ + 23}" font-size="16" font-weight="800" text-anchor="middle" {FONT}>{ch}</text>')
    s.append("</svg>")
    key = ", ".join(f"{ch} = {nm}" for nm, ch in things)
    k = rng.randrange(4)
    nm, ch = things[k]
    cx, r = spots[k]
    if rng.random() < 0.5:
        return Q("short", f'<div style="display:flex;gap:18px;align-items:flex-start"><div>Look at the map. <small>({key})</small><br><br>In which square is the <b>{nm}</b>? (Write the letter, then the number, like B3.) {{box}}</div><div>{"".join(s)}</div></div>',
                 f"{cols[cx]}{r + 1}", "letter along the bottom, then number up the side")
    # directions
    j = (k + 1) % 4
    nm2, _ = things[j]
    cx2, r2 = spots[j]
    dx, dy = cx2 - cx, r2 - r
    moves = []
    if dx:
        moves.append(f"{abs(dx)} square{'s' if abs(dx) > 1 else ''} {'right' if dx > 0 else 'left'}")
    if dy:
        moves.append(f"{abs(dy)} square{'s' if abs(dy) > 1 else ''} {'up' if dy > 0 else 'down'}")
    return Q("short", f'<div style="display:flex;gap:18px;align-items:flex-start"><div>Look at the map. <small>({key})</small><br><br>Start at the <b>{nm}</b>. Move <b>{" and then ".join(moves)}</b>. What do you reach? {{box}}</div><div>{"".join(s)}</div></div>',
             nm2, f"from {cols[cx]}{r + 1} to {cols[cx2]}{r2 + 1}")


def turns(rng, ctx):
    dirs = ["north", "east", "south", "west"]
    s = rng.randrange(4)
    t, k = rng.choice([("a quarter turn clockwise", 1), ("a half turn", 2), ("a quarter turn anticlockwise", -1), ("three quarter turns clockwise", 3)])
    ans = dirs[(s + k) % 4]
    N = ctx["name"]()
    return Q("mc", f"{N} is facing <b>{dirs[s]}</b> and makes <b>{t}</b>. Which way is {N} facing now?", ans.capitalize(), "",
             opts=[d.capitalize() for d in dirs])


# ---------------------------------------------------------------- STATISTICS
GRAPHS = [("Favourite fruit", ["Apple", "Banana", "Grapes", "Orange"], "children"), ("Favourite pet", ["Dog", "Cat", "Fish", "Bird"], "children"),
          ("Favourite sport", ["Soccer", "Swim", "Tennis", "Cricket"], "children"), ("Favourite lunch", ["Sandwich", "Pasta", "Sushi", "Wrap"], "children"),
          ("Favourite pizza", ["Cheese", "Ham", "Veggie", "Supreme"], "children"), ("Favourite colour", ["Red", "Blue", "Green", "Yellow"], "children")]


def graph_q(rng, ctx, data=None, kind=None):
    title, cats, noun, *more_t = data or rng.choice(GRAPHS)
    while True:
        big = rng.random() < 0.5
        vals = [rng.randint(1, 10) * (2 if big else 1) for _ in cats]
        if len(set(vals)) == len(vals):
            break
    ymax = 20 if max(vals) > 10 else 10
    hi, lo = vals.index(max(vals)), vals.index(min(vals))
    kind = kind or rng.choice(["more", "total", "two"])
    fig = graph_svg(title, list(zip(cats, vals)), f"Number of {noun}", ymax)
    if kind == "more":
        t = more_t[0] if more_t else "How many more children chose <b>{hi}</b> than <b>{lo}</b>?"
        q, a, note = t.format(hi=cats[hi], lo=cats[lo]), vals[hi] - vals[lo], f"{vals[hi]} − {vals[lo]}"
    elif kind == "total":
        q, a, note = "How many altogether? (Add up all the columns.)", sum(vals), " + ".join(map(str, vals))
    else:
        j1, j2 = rng.sample(range(len(cats)), 2)
        q, a, note = f"How many for <b>{cats[j1]}</b> and <b>{cats[j2]}</b> together?", vals[j1] + vals[j2], f"{vals[j1]} + {vals[j2]}"
    if ymax == 20:
        note += "; each line on this graph is 2"
    return Q("short", f'<div style="display:flex;gap:16px;align-items:flex-start;flex-wrap:wrap"><div style="flex:1;min-width:50mm">Look at the graph “{title}”.<br><br>{q} {{box}}</div><div>{fig}</div></div>', a, note)


def pictograph(rng, ctx):
    k = rng.choice([2, 5])
    cats = rng.sample(["Mon", "Tue", "Wed", "Thu", "Fri"], 4)
    cats = [c for c in ["Mon", "Tue", "Wed", "Thu", "Fri"] if c in cats]
    n = [rng.randint(1, 6) for _ in cats]
    rows = "".join(f'<tr><th>{c}</th><td style="text-align:left;font-size:16pt;letter-spacing:3px">{"★" * x}</td></tr>' for c, x in zip(cats, n))
    i = rng.randrange(4)
    j = rng.choice([x for x in range(4) if n[x] != n[i]])
    if rng.random() < 0.5:
        q, a, note = f"How many books were read on <b>{cats[i]}</b>?", n[i] * k, f"{n[i]} star{'s' if n[i] != 1 else ''} × {k}"
    else:
        q, a, note = f"How many more books were read on <b>{cats[i]}</b> than on <b>{cats[j]}</b>?" if n[i] > n[j] else f"How many fewer books were read on <b>{cats[i]}</b> than on <b>{cats[j]}</b>?", abs(n[i] - n[j]) * k, f"{abs(n[i] - n[j])} star{'s' if abs(n[i] - n[j]) != 1 else ''} × {k}"
    return Q("short", f'<div style="display:flex;gap:18px;align-items:flex-start"><div>This pictograph shows books read by Class 3K.<br><b>Key: ★ = {k} books</b><br><br>{q} {{box}}</div>'
             f'<table class="grid small">{rows}</table></div>', a, note)


def chance(rng, ctx):
    bags = [("7 red marbles and 1 blue marble", "red", "likely"), ("1 red marble and 9 blue marbles", "red", "unlikely"),
            ("6 yellow marbles", "yellow", "certain"), ("5 green marbles and 4 blue marbles", "purple", "impossible"),
            ("4 red marbles and 4 blue marbles", "red", "an even chance"), ("9 blue marbles and 1 green marble", "blue", "likely")]
    bag, col, truth = rng.choice(bags)
    opts = ["certain", "likely", "unlikely", "impossible"] if truth != "an even chance" else ["certain", "an even chance", "unlikely", "impossible"]
    return Q("mc", f"A bag has {bag}. {ctx['name']()} takes one without looking. How likely is it to be <b>{col}</b>?", truth, opts=opts)


def chance_order(rng, ctx):
    r = sorted(rng.sample(range(1, 10), 3))
    spinners = {"A": r[2], "B": r[0], "C": r[1]}
    names = list(spinners)
    rng.shuffle(names)
    desc = "<br>".join(f"Bag {k}: {spinners[k]} red and {10 - spinners[k]} blue marbles" for k in sorted(spinners))
    ans = ", ".join(sorted(spinners, key=lambda k: -spinners[k]))
    return Q("order", f"Each bag has 10 marbles.<br>{desc}<br>Write the bags in order from <b>most likely</b> to <b>least likely</b> to give a <b>red</b> marble.", ans,
             "more red marbles = more likely", items=sorted(spinners))


# ---------------------------------------------------------------- explain-your-thinking items
def explain_item(rng, ctx, kind=None):
    kind = rng.randrange(4) if kind is None else kind
    N = ctx["name"]()
    if kind == 0:
        while True:
            a, b = rng.randint(24, 48), rng.randint(15, 35)
            if a % 10 + b % 10 >= 10:
                break
        wrong = a + b - 10
        return Q("explain", f"{N} worked out {a} + {b} and got <b>{wrong}</b>. Is {N} right? Write the correct answer and explain the mistake.",
                 f"No — {a + b}", "forgot to carry the ten (or added the ones wrongly)")
    if kind == 1:
        a = rng.choice([5, 6, 7, 8]) * 100 + rng.randint(1, 3)
        b = rng.randint(124, 299)
        wrong = int("".join(str(abs(int(x) - int(y))) for x, y in zip(str(a), str(b).zfill(3))))
        if wrong == a - b:
            wrong += 100
        return Q("explain", f"{N} worked out {a} − {b} and got <b>{wrong}</b>. Is {N} right? Write the correct answer and explain the mistake.",
                 f"No — {a - b}", "took the smaller digit from the bigger one in each column instead of borrowing")
    if kind == 2:
        n = rng.randint(2, 6) * 4
        return Q("explain", f"{N} shares {n} lollies equally between 2 friends. Then 2 more friends join, and the lollies are shared again between all 4. {N} says: “Everyone still gets the same number.” Is {N} right? Explain.",
                 "No", f"{n} ÷ 2 = {n // 2} each, but {n} ÷ 4 = {n // 4} each, which is fewer")
    a, b = rng.sample(range(3, 10), 2)
    return Q("explain", f"{N} says <b>{a} × {b}</b> is the same as <b>{b} × {a}</b>. Is that true? Draw or explain why.", "Yes",
             f"both are {a * b}; rows and columns of an array can be swapped")


# ---------------------------------------------------------------- Part 2: Maths power (a little harder)
VOCAB_DEF = [
    ("What does <b>perimeter</b> mean?", "the distance all the way around a shape", ["the space inside a shape", "the number of corners", "the longest side"]),
    ("What is a <b>vertex</b> of a shape?", "a corner, where edges meet", ["a flat side", "a curved line", "the middle of a shape"]),
    ("What does <b>estimate</b> mean?", "make a sensible guess that is close", ["get the exact answer", "add up", "count backwards"]),
    ("What is the <b>area</b> of a shape?", "the amount of surface inside it", ["the distance around it", "how heavy it is", "how tall it is"]),
    ("A <b>digit</b> is", "one of the symbols 0 to 9 used to write numbers", ["a number bigger than 100", "a kind of fraction", "a measuring tool"]),
    ("Which of these is a <b>right angle</b>?", "the corner of a square", ["the corner of a triangle with a sharp point", "the middle of a circle", "the edge of a cylinder"]),
    ("A <b>quarter</b> of something is", "one of 4 equal parts", ["one of 2 equal parts", "one of 3 equal parts", "one of 10 equal parts"]),
    ("Which word means <i>the answer to a subtraction</i>?", "difference", ["sum", "product", "total"]),
    ("Which word means <i>the answer when you multiply</i>?", "product", ["sum", "difference", "remainder"]),
    ("A <b>remainder</b> is", "what is left over after sharing equally", ["the answer to an addition", "a type of angle", "a number line"]),
    ("Which unit measures <b>capacity</b> (how much a container holds)?", "litres", ["metres", "kilograms", "hours"]),
    ("A <b>face</b> of a 3D object is", "a flat surface", ["a corner", "an edge", "a curved line"]),
    ("Which word describes a shape with <b>4 equal sides and 4 right angles</b>?", "square", ["rectangle", "rhombus", "pentagon"]),
    ("A <b>tally</b> is", "a way of counting using marks in groups of five", ["a kind of graph with bars", "a measuring cup", "a type of clock"]),
    ("Which word means <i>the answer to an addition</i>?", "sum", ["difference", "product", "remainder"]),
    ("Something that is <b>impossible</b>", "can never happen", ["will certainly happen", "might happen", "happens every day"]),
    ("A shape is <b>symmetrical</b> if", "it can be folded so both halves match", ["it has four sides", "it is very big", "it has curved sides"]),
    ("What is an <b>array</b>?", "objects set out in equal rows and columns", ["a list of numbers", "a kind of triangle", "a clock face"]),
    ("Which unit measures <b>mass</b> (how heavy)?", "kilograms", ["litres", "centimetres", "minutes"]),
    ("A <b>prism</b> has", "two matching ends joined by flat faces", ["no flat faces", "only one face", "a point at the top"]),
]


def vocab_calc(rng, ctx):
    kind = rng.randrange(6)
    a, b = rng.randint(6, 9), rng.randint(4, 9)
    if kind == 0:
        x, y = rng.randint(24, 68), rng.randint(15, 39)
        return Q("short", f"What is the <b>sum</b> of {x} and {y}? {{box}}", x + y, "sum = add")
    if kind == 1:
        x, y = rng.randint(52, 95), rng.randint(17, 48)
        return Q("short", f"What is the <b>difference</b> between {x} and {y}? {{box}}", x - y, "difference = take the smaller from the bigger")
    if kind == 2:
        return Q("short", f"What is the <b>product</b> of {a} and {b}? {{box}}", a * b, "product = multiply")
    if kind == 3:
        m = rng.choice([3, 4, 6, 7, 8, 9])
        c = m * rng.randint(4, 9)
        wrong = [c + 1, c - 1, c + 2 if (c + 2) % m else c + 3]
        opts = wrong + [c]
        rng.shuffle(opts)
        return Q("mc", f"Which number is a <b>multiple</b> of {m}?", c, f"{c} = {m} × {c // m}", opts=[str(o) for o in opts])
    if kind == 4:
        x = rng.randint(13, 48)
        return Q("short", f"What is <b>double</b> {x}, then <b>halved</b> again? {{box}}", x, "doubling then halving gets you back where you started", ext=False)
    x = rng.randint(3, 9) * 4
    return Q("short", f"What is <b>one quarter</b> of {x}? {{box}}", x // 4, f"{x} ÷ 4")


def find_mistake(rng, ctx, kind):
    N = ctx["name"]()
    if kind == 0:  # forgot to carry
        while True:
            a, b = rng.randint(256, 689), rng.randint(147, 298)
            if carries(a, b) >= 1:
                break
        wrong = int("".join(str((int(x) + int(y)) % 10) for x, y in zip(str(a), str(b))))
        return Q("short", f"{N} worked out <b>{a} + {b} = {wrong}</b>. This is wrong. What is the correct answer? {{box}}", a + b, "the tens (and/or hundreds) were not carried")
    if kind == 1:  # smaller-from-larger subtraction slip
        while True:
            a, b = rng.randint(512, 846), rng.randint(167, 389)
            wrong = int("".join(str(abs(int(x) - int(y))) for x, y in zip(str(a), str(b))))
            if wrong != a - b and a > b:
                break
        return Q("short", f"{N} worked out <b>{a} − {b} = {wrong}</b>. This is wrong. What is the correct answer? {{box}}", a - b, "took the smaller digit from the bigger one instead of borrowing")
    if kind == 2:  # times-table slip
        a, b = rng.choice([(7, 8), (6, 7), (8, 9), (6, 8), (7, 9)])
        return Q("short", f"{N} says <b>{a} × {b} = {a * b - 2}</b>. What is the correct answer? {{box}}", a * b, f"{a} × {b} = {a * b}")
    if kind == 3:  # 100 minutes in an hour
        h, m = rng.randint(8, 10), rng.choice([40, 45, 50])
        add_ = rng.choice([30, 35, 40])
        wrong_m = m + add_
        fh, fm = add_minutes(h, m, add_)
        return Q("short", f"A lesson starts at <b>{h}:{m:02d}</b> and lasts <b>{add_} minutes</b>. {N} says it finishes at <b>{h}:{wrong_m}</b>. What is the correct finishing time? {{box}}",
                 clock_str(fh, fm), "there are 60 minutes in an hour, not 100")
    if kind == 4:  # place value
        h, t, o = rng.randint(2, 8), rng.randint(1, 9), rng.randint(1, 9)
        return Q("short", f"{N} wrote <b>{h} hundreds, {t} tens and {o} ones</b> as <b>{h}00{t}{o}</b>. What is the correct number? {{box}}", 100 * h + 10 * t + o, "each place holds one digit")
    p1, p2 = rng.choice([(250, 175), (325, 190), (465, 285), (150, 275)])
    return Q("short", f"{N} added <b>{money(p1)} + {money(p2)}</b> and got <b>${p1 // 100 + p2 // 100}.{(p1 % 100 + p2 % 100)}</b>. What is the correct total? ${{box}}",
             money(p1 + p2), "100 cents make a dollar — carry into the dollars")


def multi_step(rng, ctx, kind):
    N = ctx["name"]()
    if kind == 0:
        c, s, away = rng.randint(3, 5), rng.randint(23, 29), rng.randint(9, 19)
        return Q("short", f"A school has <b>{c}</b> classes with <b>{s}</b> students in each. <b>{away}</b> students are away today. How many students are at school? {{box}}",
                 c * s - away, f"{c} × {s} = {c * s}, − {away}")
    if kind == 1:
        k, ad, nk, na = rng.choice([7, 8, 9]), rng.choice([12, 14, 15]), rng.randint(2, 3), 2
        tot = nk * k + na * ad
        return Q("short", f"Tickets cost <b>${ad}</b> for adults and <b>${k}</b> for children. {N}’s family buys <b>{na} adult</b> and <b>{nk} child</b> tickets and pays with a <b>$100</b> note. How much change? ${{box}}",
                 100 - tot, f"{na} × {ad} + {nk} × {k} = {tot}; 100 − {tot}")
    if kind == 2:
        per, days = rng.choice([12, 15, 18]), rng.randint(4, 6)
        book = per * days + rng.choice([20, 36, 45])
        return Q("short", f"{N} reads <b>{per}</b> pages every day. The book has <b>{book}</b> pages. After <b>{days}</b> days, how many pages are left? {{box}}",
                 book - per * days, f"{per} × {days} = {per * days}; {book} − {per * days}")
    if kind == 3:
        h, m = rng.choice([(5, 45), (6, 15), (6, 40)])
        mv, dr = rng.choice([95, 110, 105]), rng.choice([20, 25, 35])
        fh, fm = add_minutes(h + 12, m, mv + dr)
        return Q("short", f"A movie starts at <b>{h}:{m:02d} pm</b> and lasts <b>{dur(mv)}</b>. The drive home takes <b>{dr} minutes</b>. What time does the family get home? {{box}}",
                 ampm(fh, fm), f"{mv} + {dr} = {mv + dr} minutes after {h}:{m:02d} pm")
    if kind == 4:
        d = rng.choice([3, 4, 5])
        tot = d * rng.randint(5, 9)
        n_ = d - 1
        extra = rng.randint(4, 9)
        return Q("short", f"There are <b>{tot}</b> cupcakes. <b>{n_}/{d}</b> of them are eaten, then {N} bakes <b>{extra}</b> more. How many cupcakes are there now? {{box}}",
                 tot - tot // d * n_ + extra, f"{n_}/{d} of {tot} = {tot // d * n_}; {tot} − {tot // d * n_} + {extra}")
    if kind == 5:
        a_m, a_cm, b_cm = rng.randint(1, 2), rng.choice([35, 45, 65]), rng.choice([75, 85, 90])
        tot = a_m * 100 + a_cm + b_cm
        return Q("short", f"One ribbon is <b>{a_m} m {a_cm} cm</b> long and another is <b>{b_cm} cm</b>. How long are they together? {{box}} m {{box2}} cm".replace("{box2}", '<span class="box" style="min-width:16mm"></span>'),
                 f"{tot // 100} m {tot % 100} cm", f"{a_m * 100 + a_cm} + {b_cm} = {tot} cm")
    side = rng.randint(4, 9)
    return Q("short", f"A square has a perimeter of <b>{4 * side} cm</b>. A rectangle is twice as long as the square but just as wide. What is the rectangle’s perimeter? {{box}} cm",
             f"{6 * side} cm", f"square side = {side}; rectangle {2 * side} by {side}: {2 * side} + {side} + {2 * side} + {side}")


def two_step_missing(rng, ctx):
    a, x, b = rng.randint(3, 8), rng.randint(3, 9), rng.randint(2, 15)
    if rng.random() < 0.5:
        return Q("short", f"{a} &times; {SBOX} + {b} = {a * x + b}", x, f"{a * x + b} − {b} = {a * x}, ÷ {a} = {x}")
    return Q("short", f"{SBOX} &divide; {a} &minus; {b if b < x else 1} = {x - (b if b < x else 1)}", a * x, f"{x - (b if b < x else 1)} + {b if b < x else 1} = {x}, × {a} = {a * x}")


def setting_out(rng, ctx, op):
    if op == "+":
        while True:
            a, b = rng.randint(1268, 5789), rng.randint(1456, 3897)
            if carries(a, b) >= 2:
                break
        ans = a + b
    else:
        a = rng.choice([3, 4, 5, 6, 7]) * 1000 + rng.choice([0, 0, rng.randint(1, 9)])
        b = rng.randint(1128, a - 300)
        if b % 10 <= a % 10:
            b += 7 if b % 10 < 3 else 0
        ans = a - b
    sign = "+" if op == "+" else "&minus;"
    return Q("short", f'Set this out in columns <b>neatly</b> on the grid, then work it out. <div class="big" style="margin:3px 0">{a} {sign} {b}</div><div class="sqgrid"></div>Answer: {{box}}',
             ans, f"check: {ans} {'−' if op == '+' else '+'} {b} = {a}")


def maths_power(rng, ctx, n):
    """Part 2 for paper n: 10 slightly harder questions."""
    i = n - 1
    defq, defa, defw = VOCAB_DEF[i]
    opts = [defa] + defw
    rng.shuffle(opts)
    mk = [(i * 2) % 6, (i * 2 + 3) % 6]
    ms = rng.sample(range(7), 3)
    return [Q("mc", defq, defa, "", opts=opts), vocab_calc(rng, ctx),
            find_mistake(rng, ctx, mk[0]), find_mistake(rng, ctx, mk[1]),
            multi_step(rng, ctx, ms[0]), multi_step(rng, ctx, ms[1]), multi_step(rng, ctx, ms[2]),
            two_step_missing(rng, ctx), setting_out(rng, ctx, "+"), setting_out(rng, ctx, "−")]
