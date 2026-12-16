#!/usr/bin/env python3
"""Year 3 Maths practice papers 1-20 (NAPLAN-style + Olympiad challenge).

Usage: python3 make_maths.py OUT_DIR
Writes OUT_DIR/year3-maths-paperN.html for N = 1..20. Papers 11-20 add a
5-minute Plus & Minus warm-up (column adding/subtracting with regrouping). Every answer in the key is
computed here, not typed by hand, so the key always matches the questions.
Render to PDF with topdf.mjs.
"""
import math
from fractions import Fraction
import os
import random
import sys
from itertools import combinations, permutations, product

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
FONT = 'font-family="Helvetica, Arial"'
NAMES = ["Mia", "Ben", "Zara", "Leo", "Ava", "Sam", "Ruby", "Noah", "Isla", "Kai", "Ella", "Tom", "Priya", "Jack", "Lily", "Omar"]


# ---------- small helpers ----------
def q(n, html):
    return f'<div class="q"><div class="n">{n}</div><div class="body">{html}</div></div>'


def mc(opts, layout=""):
    return f'<div class="opts {layout}">' + "".join(f"<span>{o}</span>" for o in opts) + "</div>"


BOX = '<span class="box"></span>'
SBOX = '<span class="box" style="min-width:18mm;margin:0 4px"></span>'
WORK = '<div class="work"></div>'


def money(c):
    return f"${c // 100}.{c % 100:02d}"


def clock_str(h, m):
    return f"{h}:{m:02d}"


def add_minutes(h, m, mins):
    t = h * 60 + m + mins
    return t // 60, t % 60


def ampm(h, m):
    if (h, m) == (12, 0):
        return "12 noon"
    hh = h % 12 or 12
    return f"{hh}:{m:02d} {'am' if h < 12 else 'pm'}"


def dur(mins):
    h, m = divmod(mins, 60)
    if h and m:
        return f"{h} h {m} min"
    return f"{h} h" if h else f"{m} min"


def poly(cx, cy, r, n, rot=-90):
    pts = []
    for k in range(n):
        a = math.radians(rot + 360 * k / n)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


# ---------- figures ----------
def number_line(start, step, k):
    s = ['<svg width="520" height="72" viewBox="0 0 520 72">',
         '<line x1="20" y1="40" x2="500" y2="40" stroke="#111" stroke-width="2"/>']
    for i in range(11):
        x = 20 + 48 * i
        big = i in (0, 5, 10)
        s.append(f'<line x1="{x}" y1="{40 - (9 if big else 6)}" x2="{x}" y2="{40 + (9 if big else 6)}" stroke="#111" stroke-width="{2 if big else 1.5}"/>')
    for i in (0, 5, 10):
        s.append(f'<text x="{20 + 48 * i}" y="66" font-size="14" text-anchor="middle" {FONT}>{start + i * step}</text>')
    ax = 20 + 48 * k
    s.append(f'<line x1="{ax}" y1="4" x2="{ax}" y2="24" stroke="#111" stroke-width="2.5"/><polygon points="{ax - 7},20 {ax + 7},20 {ax},31" fill="#111"/></svg>')
    return "".join(s)


def fraction_grid(cols, rows, shaded):
    w, h = cols * 40 + 10, rows * 40 + 8
    s = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    for i in range(cols * rows):
        x = 5 + (i % cols) * 40
        y = 4 + (i // cols) * 40
        s.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="{"#9a9a9a" if i < shaded else "#fff"}" stroke="#111" stroke-width="2"/>')
    s.append("</svg>")
    return "".join(s)


def clock_svg(h, m):
    cx = cy = 70
    s = [f'<svg width="140" height="140" viewBox="0 0 140 140"><circle cx="{cx}" cy="{cy}" r="64" fill="#fff" stroke="#111" stroke-width="3"/>']
    for t in range(60):
        a = math.radians(t * 6)
        r1 = 58 if t % 5 else 54
        s.append(f'<line x1="{cx + r1 * math.sin(a):.1f}" y1="{cy - r1 * math.cos(a):.1f}" x2="{cx + 62 * math.sin(a):.1f}" y2="{cy - 62 * math.cos(a):.1f}" stroke="#111" stroke-width="{2 if t % 5 == 0 else 1}"/>')
    for hr in range(1, 13):
        a = math.radians(hr * 30)
        s.append(f'<text x="{cx + 45 * math.sin(a):.1f}" y="{cy - 45 * math.cos(a) + 5:.1f}" font-size="14" font-weight="700" text-anchor="middle" {FONT}>{hr}</text>')
    ha = math.radians(((h % 12) + m / 60) * 30)
    ma = math.radians(m * 6)
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 26 * math.sin(ha):.1f}" y2="{cy - 26 * math.cos(ha):.1f}" stroke="#111" stroke-width="6" stroke-linecap="round"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 36 * math.sin(ma):.1f}" y2="{cy - 36 * math.cos(ma):.1f}" stroke="#111" stroke-width="3.5" stroke-linecap="round"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#111"/></svg>')
    return "".join(s)


def shape_el(sides, cx):
    if sides == "rect":
        return f'<rect x="{cx - 48}" y="20" width="96" height="52"'
    rot = {3: -90, 4: 45, 5: -90, 6: 0, 7: -90, 8: 22.5}[sides]
    return f'<polygon points="{poly(cx, 46, 38, sides, rot)}"'


def shapes_svg(kinds):
    s = ['<svg width="470" height="110" viewBox="0 0 470 110">']
    for kind, label, cx in zip(kinds, "ABCD", (55, 170, 285, 408)):
        s.append(shape_el(kind, cx) + ' fill="#fff" stroke="#111" stroke-width="2.5"/>')
        s.append(f'<text x="{cx}" y="104" font-size="15" font-weight="800" text-anchor="middle" {FONT}>{label}</text>')
    s.append("</svg>")
    return "".join(s)


def graph_svg(title, data, ylabel, ymax):
    step = 1 if ymax <= 10 else 2
    gx, gy = 58, 190
    unit = 160 / ymax
    g = [f'<svg width="380" height="236" viewBox="0 0 380 236">',
         f'<text x="215" y="16" font-size="14" font-weight="800" text-anchor="middle" {FONT}>{title}</text>']
    for v in range(0, ymax + 1, step):
        y = gy - v * unit
        g.append(f'<line x1="{gx}" y1="{y:.1f}" x2="{gx + 300}" y2="{y:.1f}" stroke="{"#bbb" if v else "#111"}" stroke-width="{1 if v else 2}"/>')
        if v % (2 * step) == 0:
            g.append(f'<text x="{gx - 8}" y="{y + 5:.1f}" font-size="12" text-anchor="end" {FONT}>{v}</text>')
    g.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy - 160}" stroke="#111" stroke-width="2"/>')
    bw = 300 / len(data)
    for i, (name, v) in enumerate(data):
        x = gx + bw * i + bw * 0.18
        g.append(f'<rect x="{x:.1f}" y="{gy - v * unit:.1f}" width="{bw * 0.64:.1f}" height="{v * unit:.1f}" fill="#9a9a9a" stroke="#111" stroke-width="1.5"/>')
        g.append(f'<text x="{x + bw * 0.32:.1f}" y="{gy + 18}" font-size="12.5" text-anchor="middle" {FONT}>{name}</text>')
    g.append(f'<text x="14" y="{gy - 80}" font-size="12" text-anchor="middle" {FONT} transform="rotate(-90 14 {gy - 80})">{ylabel}</text></svg>')
    return "".join(g)


def ruler_svg(a, b):
    """A 0-10 cm ruler with a bar drawn from a cm to b cm above it."""
    u, x0 = 42, 20
    s = [f'<svg width="470" height="92" viewBox="0 0 470 92">',
         f'<rect x="{x0 + a * u}" y="8" width="{(b - a) * u}" height="16" rx="3" fill="#9a9a9a" stroke="#111" stroke-width="1.5"/>',
         f'<rect x="{x0 - 10}" y="32" width="{10 * u + 20}" height="50" fill="#fff" stroke="#111" stroke-width="2"/>']
    for mm in range(0, 101):
        x = x0 + mm * u / 10
        ln = 16 if mm % 10 == 0 else (11 if mm % 5 == 0 else 6)
        s.append(f'<line x1="{x:.1f}" y1="32" x2="{x:.1f}" y2="{32 + ln}" stroke="#111" stroke-width="{1.6 if mm % 10 == 0 else 0.8}"/>')
        if mm % 10 == 0:
            s.append(f'<text x="{x:.1f}" y="66" font-size="13" text-anchor="middle" {FONT}>{mm // 10}</text>')
    s.append(f'<text x="{x0 + 5 * u}" y="78" font-size="10" text-anchor="middle" {FONT}>cm</text></svg>')
    return "".join(s)


def rect_svg(w, h, wl, hl):
    ht = max(130, h + 40) if h >= 90 else h + 40
    s = [f'<svg width="260" height="{ht}" viewBox="0 0 260 {ht}">',
         f'<rect x="40" y="18" width="{w}" height="{h}" fill="#fff" stroke="#111" stroke-width="2.5"/>',
         f'<text x="{40 + w / 2}" y="13" font-size="13" text-anchor="middle" {FONT}>{wl}</text>',
         f'<text x="{46 + w}" y="{22 + h / 2}" font-size="13" {FONT}>{hl}</text></svg>']
    return "".join(s)


def square_grid_svg(n):
    c = 34
    s = [f'<svg width="{n * c + 8}" height="{n * c + 8}" viewBox="0 0 {n * c + 8} {n * c + 8}">']
    for i in range(n + 1):
        s.append(f'<line x1="4" y1="{4 + i * c}" x2="{4 + n * c}" y2="{4 + i * c}" stroke="#111" stroke-width="2"/>')
        s.append(f'<line x1="{4 + i * c}" y1="4" x2="{4 + i * c}" y2="{4 + n * c}" stroke="#111" stroke-width="2"/>')
    s.append("</svg>")
    return "".join(s)


def strip_svg(n):
    c = 40
    return (f'<svg width="{n * c + 8}" height="{c + 8}" viewBox="0 0 {n * c + 8} {c + 8}">'
            + "".join(f'<rect x="{4 + k * c}" y="4" width="{c}" height="{c}" fill="#fff" stroke="#111" stroke-width="2"/>' for k in range(n)) + "</svg>")


def magic_html(grid):
    cells = "".join(
        f'<td style="width:12mm;height:12mm;border:1.6px solid #111;text-align:center;font-size:15pt;font-weight:700{";background:#d9d9d9" if v == "?" else ""}">{"" if v is None else v}</td>'
        + ("</tr><tr>" if i % 3 == 2 and i < 8 else "")
        for i, v in enumerate(grid))
    return f'<table style="border-collapse:collapse;margin:6px 0"><tr>{cells}</tr></table>'


# ---------- question banks (one entry per paper, index 0 = paper 1) ----------
NUMBER_LINES = [(200, 10, 3), (0, 5, 7), (100, 10, 6), (500, 10, 8), (0, 100, 4), (60, 2, 3), (300, 10, 9), (0, 50, 6), (1000, 100, 2), (40, 4, 7),
                (250, 5, 7), (0, 25, 6), (400, 20, 3), (1200, 10, 4), (90, 3, 8), (0, 1000, 7), (700, 50, 9), (36, 2, 6), (150, 10, 2), (0, 200, 8)]
FRACTIONS = [(4, 2, 6, True), (3, 1, 2, False), (4, 2, 5, False), (5, 2, 3, False), (2, 2, 1, False), (3, 2, 5, False), (4, 2, 3, False), (5, 1, 2, False), (4, 2, 4, True), (3, 2, 1, False),
             (4, 3, 3, True), (5, 2, 7, False), (3, 3, 4, False), (6, 2, 4, True), (3, 2, 4, True), (5, 1, 3, False), (4, 3, 9, True), (5, 2, 4, True), (4, 4, 4, True), (2, 4, 3, False)]
CLOCKS = [(4, 15), (7, 30), (2, 45), (9, 15), (11, 0), (5, 20), (10, 45), (3, 30), (8, 10), (6, 40),
          (1, 25), (12, 35), (4, 50), (7, 5), (9, 40), (2, 10), (11, 55), (6, 25), (3, 45), (8, 35)]
# (start h, start m, minutes) -> finish ; or (h1, m1, h2, m2) -> how long
ELAPSED = [("add", 14, 30, 105), ("between", 15, 15, 16, 50), ("add", 11, 30, 80), ("between", 8, 45, 9, 20), ("add", 14, 50, 25),
           ("between", 10, 15, 12, 0), ("add", 18, 35, 50), ("between", 13, 25, 14, 40), ("add", 7, 55, 75), ("between", 16, 40, 18, 10),
           ("add", 9, 40, 95), ("between", 13, 50, 15, 25), ("add", 15, 45, 70), ("between", 10, 35, 11, 20), ("add", 11, 20, 125),
           ("between", 8, 50, 10, 5), ("add", 16, 55, 45), ("between", 12, 40, 14, 25), ("add", 7, 35, 110), ("between", 17, 25, 19, 0)]
PATTERNS = [([4, 9, 14, 19], lambda s: s[-1] + 5), ([60, 54, 48, 42], lambda s: s[-1] - 6), ([2, 4, 8, 16], lambda s: s[-1] * 2),
            ([125, 150, 175, 200], lambda s: s[-1] + 25), ([99, 90, 81, 72], lambda s: s[-1] - 9), ([1, 3, 6, 10], lambda s: s[-1] + len(s) + 1),
            ([7, 14, 21, 28], lambda s: s[-1] + 7), ([1, 2, 4, 7, 11], lambda s: s[-1] + len(s)), ([36, 32, 28, 24], lambda s: s[-1] - 4),
            ([1, 4, 9, 16], lambda s: (len(s) + 1) ** 2),
            ([6, 12, 18, 24], lambda s: s[-1] + 6), ([500, 450, 400, 350], lambda s: s[-1] - 50), ([3, 6, 12, 24], lambda s: s[-1] * 2),
            ([1, 1, 2, 3, 5, 8], lambda s: s[-1] + s[-2]), ([81, 72, 63, 54], lambda s: s[-1] - 9), ([2, 3, 5, 8, 12], lambda s: s[-1] + len(s)),
            ([1000, 900, 800, 700], lambda s: s[-1] - 100), ([64, 32, 16, 8], lambda s: s[-1] // 2), ([11, 22, 33, 44], lambda s: s[-1] + 11),
            ([200, 175, 150, 125], lambda s: s[-1] - 25)]
PATTERN_RULES = ["add 5 each time", "subtract 6 each time", "double each time", "add 25 each time", "subtract 9 each time",
                 "add 2, then 3, then 4, then 5 …", "add 7 each time (7 times table)", "add 1, 2, 3, 4, then 5, 6 …",
                 "subtract 4 each time", "square numbers: 1×1, 2×2, 3×3 …",
                 "add 6 each time (6 times table)", "subtract 50 each time", "double each time", "add the two numbers before: 5 + 8 = 13, 8 + 13 = 21",
                 "subtract 9 each time", "add 1, 2, 3, 4, then 5, 6 …", "subtract 100 each time", "halve each time", "add 11 each time", "subtract 25 each time"]
GRAPHS = [("Favourite fruit", ["Apple", "Banana", "Grapes", "Orange"], "Number of children", [8, 5, 6, 3]),
          ("Pets at home", ["Dog", "Cat", "Fish", "Bird"], "Number of children", [14, 10, 6, 4]),
          ("Favourite sport", ["Soccer", "Swim", "Tennis", "Cricket"], "Number of children", [7, 9, 4, 6]),
          ("How we get to school", ["Walk", "Car", "Bus", "Bike"], "Number of children", [12, 16, 8, 6]),
          ("Ice cream flavours", ["Vanilla", "Choc", "Mint", "Mango"], "Number sold", [6, 10, 2, 5]),
          ("Weather in June", ["Sunny", "Cloudy", "Rainy", "Windy"], "Number of days", [10, 6, 8, 6]),
          ("Favourite colour", ["Red", "Blue", "Green", "Yellow"], "Number of children", [5, 9, 7, 3]),
          ("Books read", ["Mon", "Tue", "Wed", "Thu", "Fri"], "Number of books", [6, 12, 8, 14, 4]),
          ("Favourite season", ["Summer", "Autumn", "Winter", "Spring"], "Number of children", [9, 4, 3, 7]),
          ("Fruit sold", ["Apples", "Pears", "Plums", "Kiwi"], "Number of boxes", [18, 8, 12, 10]),
          ("Favourite pizza", ["Cheese", "Ham", "Veggie", "Supreme"], "Number of children", [12, 8, 4, 10]),
          ("Rainy days", ["Jan", "Feb", "Mar", "Apr", "May"], "Number of days", [6, 9, 4, 8, 3]),
          ("Cars that drove past", ["Red", "White", "Black", "Blue"], "Number of cars", [14, 18, 10, 6]),
          ("Favourite instrument", ["Drums", "Guitar", "Piano", "Violin"], "Number of children", [9, 7, 5, 2]),
          ("Birds in the garden", ["Magpie", "Galah", "Lorikeet", "Crow"], "Number of birds", [8, 4, 10, 6]),
          ("Library books borrowed", ["Mon", "Tue", "Wed", "Thu", "Fri"], "Number of books", [12, 6, 16, 10, 8]),
          ("Favourite drink", ["Water", "Milk", "Juice", "Smoothie"], "Number of children", [6, 3, 8, 5]),
          ("Goals scored", ["Lions", "Tigers", "Eagles", "Sharks"], "Number of goals", [7, 2, 5, 9]),
          ("Minutes spent reading", ["Mon", "Tue", "Wed", "Thu"], "Number of minutes", [20, 10, 16, 14]),
          ("Pets in Class 3B", ["Dog", "Cat", "Fish", "Rabbit"], "Number of children", [4, 7, 3, 6])]
CHANCE = [("7 red marbles and 1 blue marble", "red", "likely"), ("1 red marble and 9 blue marbles", "red", "unlikely"),
          ("6 yellow marbles", "yellow", "certain"), ("5 green marbles and 4 blue marbles", "purple", "impossible"),
          ("2 red marbles and 8 white marbles", "red", "unlikely"), ("9 blue marbles and 1 green marble", "blue", "likely"),
          ("4 red marbles and 4 blue marbles", "red", "an even chance"), ("10 white marbles", "white", "certain"),
          ("3 red marbles and 3 yellow marbles", "green", "impossible"), ("8 orange marbles and 2 pink marbles", "pink", "unlikely"),
          ("5 blue marbles and 5 red marbles", "blue", "an even chance"), ("8 green marbles", "green", "certain"),
          ("1 white marble and 7 black marbles", "white", "unlikely"), ("9 red marbles and 2 blue marbles", "red", "likely"),
          ("6 pink marbles and 4 purple marbles", "yellow", "impossible"), ("3 blue marbles and 12 yellow marbles", "yellow", "likely"),
          ("2 green marbles and 2 orange marbles", "orange", "an even chance"), ("1 gold marble and 15 silver marbles", "gold", "unlikely"),
          ("7 white marbles", "black", "impossible"), ("12 red marbles", "red", "certain")]


def build(n):
    rng = random.Random(3000 + n)
    i = n - 1
    name = lambda k: NAMES[(i * 5 + k) % len(NAMES)]
    A, key = [], []

    def add(html, ans, note=""):
        A.append((html, ans, note))

    # 1 place value
    if n >= 11:  # renaming: more than 9 tens
        h, t, o = rng.randint(2, 8), rng.randint(11, 19), rng.randint(1, 9)
        val = 100 * h + 10 * t + o
        words = f"{h} hundreds, {t} tens and {o} ones"
        opts = {str(val), f"{h}{t}{o}", f"{h}{t % 10}{o}", str(val + 100)}
    elif n <= 5:
        h, t, o = rng.randint(2, 9), rng.choice([0, rng.randint(1, 9)]), rng.randint(1, 9)
        val = 100 * h + 10 * t + o
        words = f"{h} hundreds, {t} {'ten' if t == 1 else 'tens'} and {o} {'one' if o == 1 else 'ones'}"
        opts = {str(val), f"{h}{o}", f"{h}{o}{t}" if t else f"{h}{o}0", f"{h}00{t}{o}"}
    else:
        th, h, t, o = rng.randint(1, 9), rng.randint(0, 9), rng.randint(1, 9), rng.choice([0, rng.randint(1, 9)])
        if h == 0 and o == 0:
            o = 4
        val = 1000 * th + 100 * h + 10 * t + o
        words = f"{th} {'thousand' if th == 1 else 'thousands'}, {h} {'hundred' if h == 1 else 'hundreds'}, {t} {'ten' if t == 1 else 'tens'} and {o} {'one' if o == 1 else 'ones'}"
        opts = {str(val), f"{th}{h}{o}{t}", f"{th}{t}{h}{o}", f"{th}0{h}{t}{o}"}
    opts = sorted(sorted(opts - {str(val)}), key=lambda s: rng.random())[:3] + [str(val)]
    rng.shuffle(opts)
    add(f"What number is <b>{words}</b>?" + mc(opts), str(val), f"{t} tens = {t * 10}, so {h * 100} + {t * 10} + {o}" if n >= 11 else "")

    # 2 largest / smallest
    digs = rng.sample(range(1, 10), 3) + [0]
    nums = sorted({int("".join(map(str, p))) for p in permutations(digs) if p[0] != 0}, key=lambda _: rng.random())[:4]
    big = n % 2 == 1
    ans = max(nums) if big else min(nums)
    add(f"Which number is the <b>{'largest' if big else 'smallest'}</b>?" + mc([str(x) for x in nums]), str(ans))

    # 3 add, 4 subtract (with regrouping); papers 11+ use word problems, subtracting across a zero
    if n >= 11:
        j = i - 10
        while True:
            a, b = rng.randint(236, 587), rng.randint(148, 389)
            if a % 10 + b % 10 >= 10 and a // 10 % 10 + b // 10 % 10 >= 9:
                break
        add_t = ["There were <b>{a}</b> people at the pool in the morning and <b>{b}</b> in the afternoon. How many people came altogether?",
                 "A library has <b>{a}</b> picture books and <b>{b}</b> chapter books. How many books is that altogether?",
                 "{N} scored <b>{a}</b> points in the first game and <b>{b}</b> points in the second game. What is {N}’s total?",
                 "A farmer picked <b>{a}</b> apples on Monday and <b>{b}</b> apples on Tuesday. How many apples did the farmer pick?",
                 "A train has <b>{a}</b> people in the front half and <b>{b}</b> people in the back half. How many people are on the train?",
                 "{N} walked <b>{a}</b> metres to the shop and then <b>{b}</b> metres to the park. How far did {N} walk?",
                 "On Saturday <b>{a}</b> people went to the show. On Sunday <b>{b}</b> people went. How many people went on both days?",
                 "A school collected <b>{a}</b> cans in Term 1 and <b>{b}</b> cans in Term 2. How many cans did it collect?",
                 "A shop sold <b>{a}</b> ice creams on Friday and <b>{b}</b> on Saturday. How many ice creams did it sell?",
                 "{N} has <b>{a}</b> stickers and is given <b>{b}</b> more. How many stickers does {N} have now?"][j]
        add(add_t.format(a=a, b=b, N=name(0)) + " " + BOX, str(a + b), f"{a} + {b}: carry in the ones and the tens")
        while True:
            a = rng.choice([4, 5, 6, 7, 8]) * 100 + rng.choice([0, 0, rng.randint(1, 8)])
            b = rng.randint(118, a - 45)
            if b % 10 > a % 10 and b // 10 % 10 > 0:
                break
        sub_t = ["A school has <b>{a}</b> students. <b>{b}</b> of them are boys. How many are girls?",
                 "{N} needs <b>{a}</b> points to win. {N} has <b>{b}</b> points. How many more points does {N} need?",
                 "A plane has <b>{a}</b> seats. <b>{b}</b> people are on board. How many seats are empty?",
                 "A tree is <b>{a}</b> cm tall. A bush is <b>{b}</b> cm tall. How much taller is the tree?",
                 "A jar held <b>{a}</b> jelly beans. <b>{b}</b> were eaten. How many are left?",
                 "{N} is reading a book with <b>{a}</b> pages. {N} has read <b>{b}</b> pages. How many pages are left to read?",
                 "A ribbon is <b>{a}</b> cm long. <b>{b}</b> cm is cut off. How long is the ribbon now?",
                 "There were <b>{a}</b> tickets for the concert. <b>{b}</b> have been sold. How many are left?",
                 "What is the difference between <b>{a}</b> and <b>{b}</b>?",
                 "A bike costs <b>${a}</b>. {N} has saved <b>${b}</b>. How much more money does {N} need?"][j]
        pre = "$" if "$" in sub_t else ""
        add(sub_t.format(a=a, b=b, N=name(1)) + f" {pre}{BOX}", f"{pre}{a - b}", f"{a} − {b} (borrow across the zero); check: {a - b} + {b} = {a}")
    else:
        while True:
            a, b = rng.randint(128, 486), rng.randint(37, 298)
            if a % 10 + b % 10 >= 10:
                break
        add(f"{a} + {b} = {BOX}", str(a + b))
        while True:
            a, b = rng.randint(402, 905), rng.randint(118, 389)
            if a % 10 < b % 10 and a - b > 50:
                break
        add(f"{a} &minus; {b} = {BOX}", str(a - b))

    # 5 times fact, 6 division fact
    if n <= 3:
        x, y = rng.randint(6, 9), rng.randint(4, 9)
        add(f"{x} &times; {y} = {BOX}", str(x * y))
    else:  # stretch: 2-digit x 1-digit
        x, y = rng.randint(13, 29), rng.randint(3, 5)
        if n >= 11 and x % 10 == 0:
            x += 3
        add(f"{x} &times; {y} = {BOX}", str(x * y), f"{x // 10 * 10} × {y} = {x // 10 * 10 * y}, {x % 10} × {y} = {x % 10 * y}")
    x, y = rng.randint(3, 9), rng.randint(6, 9)
    add(f"{x * y} &divide; {x} = {BOX}", str(y))

    # 7 multiplication story, 8 division story
    mult = [("rows of chairs", 6, 7, "There are {a} rows of chairs with {b} chairs in each row. How many chairs are there altogether?"),
            ("egg boxes", 5, 6, "{N} buys {a} boxes of eggs. Each box holds {b} eggs. How many eggs does {N} have?"),
            ("spiders", 4, 8, "A spider has 8 legs. How many legs do {a} spiders have altogether?"),
            ("tables", 9, 4, "A classroom has {a} tables. Each table has {b} legs. How many table legs are there?"),
            ("weeks", 7, 7, "{N} goes on holiday for {a} weeks. How many days is that?"),
            ("teams", 8, 5, "There are {a} basketball teams with {b} players in each team. How many players are there?"),
            ("cars", 6, 4, "A car park has {a} cars. How many wheels is that altogether?"),
            ("trays", 3, 12, "{N} bakes {a} trays of cupcakes with {b} cupcakes on each tray. How many cupcakes is that?"),
            ("packets", 9, 6, "Stickers come in packets of {b}. {N} buys {a} packets. How many stickers does {N} get?"),
            ("bikes", 8, 3, "A shop has {a} tricycles. Each tricycle has {b} wheels. How many wheels are there?"),
            ("carrots", 8, 6, "A garden has {a} rows of carrots with {b} carrots in each row. How many carrots are there?"),
            ("juice", 7, 8, "Juice boxes come in packs of {b}. {N} buys {a} packs. How many juice boxes is that?"),
            ("octopus", 9, 8, "An octopus has {b} arms. How many arms do {a} octopuses have altogether?"),
            ("weeks", 4, 7, "There are {b} days in a week. How many days are there in {a} weeks?"),
            ("crayons", 6, 9, "{N} has {a} boxes of crayons. Each box has {b} crayons. How many crayons are there altogether?"),
            ("starfish", 7, 5, "A starfish has {b} arms. How many arms do {a} starfish have altogether?"),
            ("chairs", 9, 9, "Chairs are set out in {a} rows with {b} chairs in each row. How many chairs are there?"),
            ("toy cars", 8, 4, "A toy shop has {a} toy cars. Each car has {b} wheels. How many wheels is that?"),
            ("dozen", 6, 12, "{N} bakes {a} dozen cupcakes. A dozen is {b}. How many cupcakes is that?"),
            ("cricket", 5, 11, "A cricket team has {b} players. How many players are there in {a} teams?")]
    _, a, b, text = mult[i]
    add(text.format(a=a, b=b, N=name(0)) + " " + BOX, str(a * b), f"{a} × {b}")
    div = [(36, 4, "{t} stickers are shared equally between {d} friends. How many stickers does each friend get?"),
           (40, 5, "{t} apples are packed into bags of {d}. How many bags are needed?"),
           (42, 6, "{t} children get into teams of {d}. How many teams are there?"),
           (56, 8, "{N} has {t} beads. She threads {d} beads on each bracelet. How many bracelets can she make?"),
           (63, 7, "{t} days is how many weeks?"),
           (48, 6, "{N} shares {t} grapes equally onto {d} plates. How many grapes go on each plate?"),
           (72, 9, "{t} pencils are put into {d} equal bundles. How many pencils are in each bundle?"),
           (54, 6, "A farmer puts {t} eggs into cartons of {d}. How many cartons does she fill?"),
           (45, 5, "{t} cents is shared equally between {d} children. How many cents does each child get?"),
           (64, 8, "{t} chairs are set out in {d} equal rows. How many chairs are in each row?"),
           (32, 4, "{t} children sit at tables of {d}. How many tables are needed?"),
           (54, 9, "{N} shares {t} marbles equally between {d} friends. How many marbles does each friend get?"),
           (49, 7, "{t} days is how many weeks?"),
           (81, 9, "{t} stickers are shared equally between {d} children. How many stickers does each child get?"),
           (42, 7, "A teacher puts {t} books on shelves, {d} books on each shelf. How many shelves does the teacher fill?"),
           (35, 5, "Lollies cost {d}c each. How many lollies can {N} buy with {t}c?"),
           (72, 8, "{t} eggs are packed in rows of {d}. How many rows are there?"),
           (24, 3, "Some tricycles have {t} wheels altogether. A tricycle has {d} wheels. How many tricycles are there?"),
           (56, 7, "{N} reads {t} pages in {d} days, the same number each day. How many pages does {N} read each day?"),
           (90, 10, "{t} cents is how many 10c coins?")]
    t, d, text = div[i]
    add(text.format(t=t, d=d, N=name(1)) + " " + BOX, str(t // d), f"{t} ÷ {d}")

    # 9-11 add/subtract balance equations (one with the box being added, one taken from, one taken away)
    def balance(form):
        while True:
            a, b, c = rng.randint(6, 45), rng.randint(8, 50), rng.randint(4, 30)
            big_ = rng.randint(52, 98)
            forms = {
                "a+?=b+c": (f"{a} + {SBOX} = {b} + {c}", b + c - a),
                "?+a=b-c": (f"{SBOX} + {a} = {big_} &minus; {c}", big_ - c - a),
                "a+b=c+?": (f"{a} + {b} = {c} + {SBOX}", a + b - c),
                "a-b=?+c": (f"{big_} &minus; {b} = {SBOX} + {c}", big_ - b - c),
                "?-a=b+c": (f"{SBOX} &minus; {a} = {b} + {c}", a + b + c),
                "?-a=b-c": (f"{SBOX} &minus; {c} = {big_} &minus; {b}", big_ - b + c),
                "a+b=?-c": (f"{a} + {b} = {SBOX} &minus; {c}", a + b + c),
                "a-?=b+c": (f"{big_} &minus; {SBOX} = {b} + {c}", big_ - b - c),
                "a-?=b-c": (f"{big_} &minus; {SBOX} = {b} &minus; {c}", big_ - b + c),
            }
            html, ans = forms[form]
            if 3 <= ans <= 99 and (form != "a-?=b-c" or b > c) and (form != "?-a=b-c" or big_ > b) and b != c:
                return html, ans

    add_forms = ["a+?=b+c", "?+a=b-c", "a+b=c+?", "a-b=?+c"]
    min_forms = ["?-a=b+c", "?-a=b-c", "a+b=?-c"]
    sub_forms = ["a-?=b+c", "a-?=b-c"]
    if n == 1:  # the example from the brief: 9 + ( ) = 11 + 25
        add(f"9 + {SBOX} = 11 + 25 &nbsp;<small>(both sides must be equal)</small>", "27", "11 + 25 = 36, and 9 + 27 = 36")
    else:
        html, ans = balance(add_forms[i % 4])
        add(html + " &nbsp;<small>(both sides must be equal)</small>", str(ans), "work out the full side first")
    for f in (min_forms[i % 3], sub_forms[i % 2]):
        html, ans = balance(f)
        add(html, str(ans), "")

    # 12 times / divide missing number
    k = i % 6
    if k == 0:
        a, b = rng.randint(6, 9), rng.randint(3, 9)
        html, ans = f"{a} &times; {SBOX} = {a * b}", b
    elif k == 1:
        a, b = rng.randint(3, 6), rng.randint(5, 9)
        html, ans = f"{SBOX} &divide; {a} = {b}", a * b
    elif k == 2:
        html, ans = f"4 &times; 6 = 8 &times; {SBOX}", 3
    elif k == 3:
        a, b = rng.randint(6, 9), rng.randint(6, 9)
        html, ans = f"{a * b} &divide; {SBOX} = {b}", a
    elif k == 4:
        a, s = 4, 7
        html, ans = f"{SBOX} &times; {a} = 20 + 8", s
    else:
        html, ans = f"5 &times; 6 = {SBOX} + 12", 18
    if n == 9:
        html, ans = f"3 &times; 8 = 6 &times; {SBOX}", 4
    if n == 10:
        html, ans = f"{SBOX} &divide; 3 = 10 &minus; 4", 18
    if n >= 11:  # (left with ? as the box, right side, answer) — each checked below
        q12 = [("6 * ?", "3 * 8", 4), ("? / 4", "9", 36), ("7 * 4", "? + 8", 20), ("56 / ?", "7", 8), ("? * 5", "50 - 15", 7),
               ("9 * 3", "3 * ?", 9), ("48 / 6", "? - 2", 10), ("? * 6", "18 + 12", 5), ("8 * 5", "4 * ?", 10), ("? / 7", "2 + 4", 42)][n - 11]
        left, right, ans = q12
        assert eval(left.replace("?", str(ans))) == eval(right.replace("?", str(ans)))
        pretty = lambda e: e.replace("*", "&times;").replace("/", "&divide;").replace("-", "&minus;").replace("?", SBOX)
        html = f"{pretty(left)} = {pretty(right)}"
    add(html, str(ans))

    # 13 number line
    st, sp, kk = NUMBER_LINES[i]
    add('What number is the arrow pointing to?<div class="fig">' + number_line(st, sp, kk) + '</div><span class="box" style="margin-left:0"></span>',
        str(st + kk * sp), f"each small mark is {sp}")

    # 14 fraction
    cols, rows, sh, equiv = FRACTIONS[i]
    tot = cols * rows
    g = math.gcd(sh, tot)
    simple = f"{sh // g}/{tot // g}"
    if equiv:
        correct = simple
        opts = [simple, f"{sh}/{tot - sh}", f"{tot - sh}/{tot}", f"1/{tot // g + 1}"]
        note = f"{sh} of {tot} equal parts = {simple}"
    else:
        correct = f"{sh}/{tot}"
        opts = [correct, f"{tot - sh}/{tot}", f"{sh}/{tot + 1}", f"{tot}/{sh}"]
        note = f"{sh} of {tot} equal parts"
    # no distractor may be worth the same as the answer (e.g. 4/8 when 1/2 is shaded)
    val = Fraction(sh, tot)
    opts = [o for k, o in enumerate(opts) if k == 0 or Fraction(*map(int, o.split("/"))) != val]
    for extra in (f"{sh}/{tot + 2}", f"{tot}/{sh + tot}", f"{sh + 1}/{tot}"):
        if len(opts) < 4 and Fraction(*map(int, extra.split("/"))) != val and extra not in opts:
            opts.append(extra)
    opts = list(dict.fromkeys(opts))
    rng.shuffle(opts)
    add('What fraction of the shape is shaded?<div class="fig">' + fraction_grid(cols, rows, sh) + "</div>" + mc(opts), correct, note)

    # 15-16 money
    items = [("pencil", "ruler"), ("juice", "apple"), ("comic", "yo-yo"), ("drink", "sandwich"), ("ball", "whistle"),
             ("notebook", "pen"), ("muffin", "milk"), ("sticker book", "marker"), ("cap", "bottle of water"), ("bus ticket", "banana"),
             ("hat", "scarf"), ("comic", "icy pole"), ("kite", "ball of string"), ("puzzle", "pencil case"), ("toy car", "balloon"),
             ("book", "bookmark"), ("smoothie", "muffin"), ("frisbee", "tube of sunscreen"), ("paintbrush", "pot of paint"), ("lunchbox", "drink bottle")]
    p1, p2 = rng.randrange(115, 395, 5), rng.randrange(120, 380, 5)
    note_paid = 500 if p1 + p2 < 480 else 1000
    it1, it2 = items[i]
    N = name(2)
    add(f"{N} buys a {it1} for <b>{money(p1)}</b> and a {it2} for <b>{money(p2)}</b>. How much does {N} spend altogether? $<span class=\"box\"></span>",
        money(p1 + p2), f"{money(p1)} + {money(p2)}")
    add(f"{N} pays with a <b>${note_paid // 100} note</b>. How much change does {N} get? $<span class=\"box\"></span>",
        money(note_paid - p1 - p2), f"${note_paid // 100}.00 − {money(p1 + p2)}")

    # 17 clock
    h, m = CLOCKS[i]
    c_opts = {clock_str(h, m)}
    for hh, mm in (((h % 12) + 1, m), (h, (m + 30) % 60), ((m // 5) or 12, (h * 5) % 60), ((h - 2) % 12 + 1, m)):
        if len(c_opts) < 4:
            c_opts.add(clock_str(hh, mm))
    c_opts = sorted(c_opts)
    rng.shuffle(c_opts)
    words = {0: f"{h} o'clock", 15: f"quarter past {h}", 30: f"half past {h}", 45: f"quarter to {h % 12 + 1}"}.get(m, f"{m} minutes past {h}" if m < 30 else f"{60 - m} minutes to {h % 12 + 1}")
    add('<div style="display:flex;gap:18px;align-items:center"><div>What time does this clock show?' + mc(c_opts, "two") + "</div><div>" + clock_svg(h, m) + "</div></div>",
        clock_str(h, m), words)

    # 18 elapsed time
    e = ELAPSED[i]
    if e[0] == "add":
        _, sh_, sm, mins = e
        fh, fm = add_minutes(sh_, sm, mins)
        event = ["A movie", "A football game", "A school concert", "A swimming lesson", "A birthday party", "A library visit", "A puppet show", "A cooking class", "A bus trip", "A music lesson",
                 "A dance class", "A soccer match", "A science show", "A tennis lesson", "A school play", "A swimming carnival",
                 "A train trip", "A painting class", "A magic show", "A bike ride"][i]
        add(f"{event} starts at <b>{ampm(sh_, sm)}</b> and goes for <b>{dur(mins)}</b>. What time does it finish? {BOX}", ampm(fh, fm), f"{ampm(sh_, sm)} + {dur(mins)}")
    else:
        _, h1, m1, h2, m2 = e
        mins = (h2 * 60 + m2) - (h1 * 60 + m1)
        add(f"{name(3)} started reading at <b>{ampm(h1, m1)}</b> and stopped at <b>{ampm(h2, m2)}</b>. How long did {name(3)} read for? {BOX}", dur(mins), f"{mins} minutes")

    # 19 measurement
    meas = [
        ("A rope is 2 metres long. How many centimetres long is the rope? " + BOX + " cm", "200 cm", "1 m = 100 cm"),
        ("Which unit is best for measuring how much water a bathtub holds?" + mc(["centimetres", "kilograms", "litres", "metres"]), "litres", ""),
        ("A ribbon is 1 metre long. Sam cuts off 35 cm. How long is the piece that is left? " + BOX + " cm", "65 cm", "100 − 35"),
        ("How many grams are in 2 kilograms? " + BOX + " g", "2000 g", "1 kg = 1000 g"),
        ("What is the perimeter (distance all the way around) of this rectangle?<div class=\"fig\">" + rect_svg(150, 90, "6 cm", "4 cm") + "</div>" + BOX + " cm", "20 cm", "6 + 4 + 6 + 4"),
        ("Which is the <b>heaviest</b>?" + mc(["1 kg", "900 g", "1200 g", "1 kg 50 g"]), "1200 g", "1 kg 50 g = 1050 g, so 1200 g is heaviest"),
        ("A jug holds 2 litres. How many 250 mL cups can it fill? " + BOX, "8", "1 L = 1000 mL; 4 cups per litre"),
        ("How long is the grey bar?<div class=\"fig\">" + ruler_svg(2, 9) + "</div>" + BOX + " cm", "7 cm", "it starts at 2, not 0: 9 − 2"),
        ("Which unit is best for measuring the length of a swimming pool?" + mc(["millilitres", "metres", "kilograms", "centimetres"]), "metres", ""),
        ("A square has sides of 7 cm. What is its perimeter? " + BOX + " cm", "28 cm", "4 × 7"),
        ("A plank is 3 metres long. How many centimetres long is it? " + BOX + " cm", "300 cm", "1 m = 100 cm"),
        ("A bag of flour weighs 1 kg. Mum uses 350 g. How many grams are left? " + BOX + " g", "650 g", "1 kg = 1000 g; 1000 − 350"),
        ("Which unit is best for measuring how heavy a dog is?" + mc(["litres", "kilograms", "centimetres", "millilitres"]), "kilograms", ""),
        ("What is the perimeter of this rectangle?<div class=\"fig\">" + rect_svg(150, 60, "8 cm", "3 cm") + "</div>" + BOX + " cm", "22 cm", "8 + 3 + 8 + 3"),
        ("A bottle holds 1 litre of water. Ava pours out 400 mL. How much water is left? " + BOX + " mL", "600 mL", "1 L = 1000 mL; 1000 − 400"),
        ("How long is the grey bar?<div class=\"fig\">" + ruler_svg(3, 8) + "</div>" + BOX + " cm", "5 cm", "it starts at 3, not 0: 8 − 3"),
        ("Which is the <b>longest</b>?" + mc(["1 m", "90 cm", "1 m 20 cm", "110 cm"]), "1 m 20 cm", "1 m 20 cm = 120 cm"),
        ("A rectangle has a perimeter of 18 cm. Its long sides are 6 cm each. How long is each short side? " + BOX + " cm", "3 cm", "6 + 6 = 12, 18 − 12 = 6, 6 ÷ 2 = 3"),
        ("Leo is 132 cm tall. His sister is 18 cm shorter. How tall is his sister? " + BOX + " cm", "114 cm", "132 − 18"),
        ("How many minutes are there in 2 hours? " + BOX, "120", "60 + 60"),
    ]
    add(*meas[i])

    # 20 shapes
    poly_q = {0: 6, 2: 8, 6: 5, 9: 7, 10: 8, 13: 6, 16: 5, 19: 4}
    if i in poly_q:
        target = poly_q[i]
        pool = [k for k in [3, 4, 5, 6, 7, 8] if k != target]
        kinds = rng.sample(pool, 3) + [target]
        rng.shuffle(kinds)
        names_ = {3: "triangle", 4: "square", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon"}
        letter = "ABCD"[kinds.index(target)]
        add(f"Which shape has exactly <b>{target}</b> sides?<div class=\"fig\">" + shapes_svg(kinds) + "</div>" + mc(list("ABCD")),
            f"{letter} ({names_[target]})", ", ".join(f"{l} {names_[k]} {k}" for l, k in zip("ABCD", kinds)))
    else:
        solid = {1: ("cube", "edges", 12), 3: ("square pyramid", "faces", 5), 4: ("cylinder", "flat faces", 2),
                 5: ("triangular prism", "vertices (corners)", 6), 7: ("square", "lines of symmetry", 4), 8: ("rectangular prism (box shape)", "vertices (corners)", 8),
                 11: ("triangular pyramid", "faces", 4), 12: ("cube", "faces", 6), 14: ("rectangle", "lines of symmetry", 2),
                 15: ("square pyramid", "vertices (corners)", 5), 17: ("triangular prism", "faces", 5), 18: ("cylinder", "curved surfaces", 1)}[i]
        shape, what, ans = solid
        add(f"How many <b>{what}</b> does a {shape} have? {BOX}", str(ans))

    # 21-22 graph
    title, cats, ylabel, vals = GRAPHS[i]
    ymax = 10 if max(vals) <= 10 else 20
    hi = max(range(len(vals)), key=lambda j: vals[j])
    lo = min(range(len(vals)), key=lambda j: vals[j])
    noun = ylabel.replace("Number of ", "").replace("Number ", "")
    graph_q = {
        "Weather in June": "How many more <b>{hi}</b> days were there than <b>{lo}</b> days?",
        "Fruit sold": "How many more boxes of <b>{hi}</b> were sold than boxes of <b>{lo}</b>?",
        "Rainy days": "How many more rainy days were there in <b>{hi}</b> than in <b>{lo}</b>?",
        "Cars that drove past": "How many more <b>{hi}</b> cars drove past than <b>{lo}</b> cars?",
        "Birds in the garden": "How many more <b>{hi}</b> birds than <b>{lo}</b> birds were in the garden?",
        "Library books borrowed": "How many more books were borrowed on <b>{hi}</b> than on <b>{lo}</b>?",
        "Goals scored": "How many more goals did the <b>{hi}</b> score than the <b>{lo}</b>?",
        "Minutes spent reading": "How many more minutes were spent reading on <b>{hi}</b> than on <b>{lo}</b>?",
    }
    if title in graph_q:
        q21 = graph_q[title].format(hi=cats[hi], lo=cats[lo]) + f" {BOX}"
    elif title == "Ice cream flavours":
        q21 = f"How many more <b>{cats[hi]}</b> ice creams were sold than <b>{cats[lo]}</b>? {BOX}"
    elif title == "Books read":
        q21 = f"How many more books were read on <b>{cats[hi]}</b> than on <b>{cats[lo]}</b>? {BOX}"
    else:
        q21 = f"How many more {noun} chose <b>{cats[hi]}</b> than <b>{cats[lo]}</b>? {BOX}" if noun == "children" else f"How many more {noun} for <b>{cats[hi]}</b> than <b>{cats[lo]}</b>? {BOX}"
    intro = "The graph shows the results." if noun == "children" else f"Look at the graph called “{title}”."
    add(f'<div style="display:flex;gap:18px;align-items:flex-start;flex-wrap:wrap"><div style="flex:1;min-width:52mm">{intro}<br><br>{q21}</div><div>' + graph_svg(title, list(zip(cats, vals)), ylabel, ymax) + "</div></div>",
        str(vals[hi] - vals[lo]), f"{vals[hi]} − {vals[lo]}" + ("; each line on this graph is 2" if ymax == 20 else ""))
    qn = 21
    if i % 2 == 0:
        add(f"Look at the graph in question {qn}. What is the total for all the columns? {BOX}", str(sum(vals)), " + ".join(map(str, vals)))
    else:
        j1, j2 = sorted({hi, lo} ^ set(range(len(vals))))[:2]
        add(f"Look at the graph in question {qn}. What is the total for <b>{cats[j1]}</b> and <b>{cats[j2]}</b> together? {BOX}", str(vals[j1] + vals[j2]), f"{vals[j1]} + {vals[j2]}")

    # 23 pattern
    seq, rule = PATTERNS[i]
    s = list(seq)
    s.append(rule(s))
    s.append(rule(s))
    shown = ", &nbsp;".join(map(str, seq))
    add(f'What are the next two numbers in this pattern?<div style="margin-top:6px;font-size:14pt;letter-spacing:1px">{shown}, <span class="box" style="min-width:20mm"></span>, <span class="box" style="min-width:20mm"></span></div>',
        f"{s[-2]}, {s[-1]}", PATTERN_RULES[i] + " (both needed for the mark)")

    # 24 two-step problem
    two = [("Pencils come in packs of 6. {N} buys 5 packs and gives away 8 pencils. How many pencils does {N} have left?", 5 * 6 - 8, "5 × 6 = 30, 30 − 8 = 22"),
           ("Muffins come in boxes of 4. {N} buys 7 boxes and the family eats 9 muffins. How many muffins are left?", 7 * 4 - 9, "7 × 4 = 28, 28 − 9 = 19"),
           ("{N} saves $5 every week for 8 weeks, then spends $14 on a book. How much money is left?", 5 * 8 - 14, "5 × 8 = 40, 40 − 14 = 26 → $26"),
           ("There are 3 buses with 9 children on each bus, and 6 more children walk. How many children are there altogether?", 3 * 9 + 6, "3 × 9 = 27, 27 + 6 = 33"),
           ("24 children make teams of 4. Each team gets 3 balls. How many balls are needed?", 24 // 4 * 3, "24 ÷ 4 = 6 teams, 6 × 3 = 18"),
           ("{N} has 50 cards and gives 6 friends 7 cards each. How many cards does {N} have left?", 50 - 6 * 7, "6 × 7 = 42, 50 − 42 = 8"),
           ("A bag holds 8 oranges. How many oranges are in 6 bags and 5 loose oranges?", 6 * 8 + 5, "6 × 8 = 48, 48 + 5 = 53"),
           ("35 stickers are shared equally between 5 children. Then each child gets 4 more. How many stickers does each child have now?", 35 // 5 + 4, "35 ÷ 5 = 7, 7 + 4 = 11"),
           ("Tickets cost $9 each. {N} buys 4 tickets and pays with a $50 note. How much change does {N} get?", 50 - 4 * 9, "4 × 9 = 36, 50 − 36 = 14 → $14"),
           ("A spider has 8 legs and a beetle has 6 legs. How many legs do 3 spiders and 2 beetles have altogether?", 3 * 8 + 2 * 6, "24 + 12 = 36"),
           ("{N} had 125 stickers, got 48 more for a birthday, then gave 36 away. How many stickers does {N} have now?", 125 + 48 - 36, "125 + 48 = 173, 173 − 36 = 137"),
           ("A bus had 38 people on it. At the first stop 15 got off and 9 got on. How many people are on the bus now?", 38 - 15 + 9, "38 − 15 = 23, 23 + 9 = 32"),
           ("Pens cost $3 each. {N} buys 6 pens and pays with a $20 note. How much change does {N} get?", 20 - 6 * 3, "6 × 3 = 18, 20 − 18 = 2 → $2"),
           ("A school has 245 boys and 238 girls. 150 children go on an excursion. How many children stay at school?", 245 + 238 - 150, "245 + 238 = 483, 483 − 150 = 333"),
           ("{N} reads 8 pages every day for 7 days, then 5 more pages. How many pages is that altogether?", 8 * 7 + 5, "8 × 7 = 56, 56 + 5 = 61"),
           ("A hall has 400 seats. 168 adults and 145 children sit down. How many seats are empty?", 400 - 168 - 145, "168 + 145 = 313, 400 − 313 = 87"),
           ("Apples are packed in bags of 6. A shop has 9 bags and sells 4 bags. How many apples are left?", (9 - 4) * 6, "9 − 4 = 5 bags, 5 × 6 = 30"),
           ("{N} has $50, then spends $17 on a book and $8 on lunch. How much money is left?", 50 - 17 - 8, "17 + 8 = 25, 50 − 25 = 25 → $25"),
           ("A farmer collected 156 eggs. 27 were cracked. The farmer sold 100 of the good eggs. How many good eggs are left?", 156 - 27 - 100, "156 − 27 = 129, 129 − 100 = 29"),
           ("A rope is 90 cm long. {N} cuts off 3 pieces that are each 25 cm long. How many centimetres of rope are left?", 90 - 3 * 25, "3 × 25 = 75, 90 − 75 = 15 (cm)")]
    text, ans, note = two[i]
    pre = "$" if "$" in note else ""
    add(text.format(N=name(4)) + f" {pre}{BOX}", f"{pre}{ans}", note)

    # 25 chance
    bag, colour, truth = CHANCE[i]
    opts = ["certain", "likely", "unlikely", "impossible"] if truth != "an even chance" else ["certain", "an even chance", "unlikely", "impossible"]
    add(f"A bag has {bag}. {name(5)} takes one marble without looking. How likely is it to be <b>{colour}</b>?" + mc(opts), truth)

    # 26 rounding / estimating
    rnd = [("Round <b>467</b> to the nearest ten.", "470"), ("Round <b>382</b> to the nearest hundred.", "400"),
           ("Round <b>745</b> to the nearest ten.", "750"), ("Which is the best estimate for 198 + 403?" + mc(["500", "600", "700", "800"]), "600"),
           ("Round <b>1650</b> to the nearest hundred.", "1700"), ("Which is the best estimate for 61 + 29 + 48?" + mc(["120", "140", "160", "180"]), "140"),
           ("Round <b>238</b> to the nearest hundred.", "200"), ("Round <b>995</b> to the nearest ten.", "1000"),
           ("Which is the best estimate for 812 − 397?" + mc(["300", "400", "500", "600"]), "400"), ("Round <b>2549</b> to the nearest hundred.", "2500"),
           ("Round <b>654</b> to the nearest ten.", "650"), ("Round <b>2350</b> to the nearest hundred.", "2400"),
           ("Which is the best estimate for 389 + 412?" + mc(["700", "800", "900", "1000"]), "800"), ("Round <b>4096</b> to the nearest hundred.", "4100"),
           ("Which is the best estimate for 905 − 497?" + mc(["300", "400", "500", "600"]), "400"), ("Round <b>1999</b> to the nearest ten.", "2000"),
           ("Which is the best estimate for 49 + 51 + 98?" + mc(["150", "200", "250", "300"]), "200"), ("Round <b>3450</b> to the nearest thousand.", "3000"),
           ("Round <b>865</b> to the nearest hundred.", "900"), ("Which is the best estimate for 6 × 49?" + mc(["240", "300", "350", "400"]), "300")]
    text, ans = rnd[i]
    add(text + ("" if "mc" in text or "opts" in text else f" {BOX}"), ans)

    return A


# ---------- Olympiad Part B: 6 per paper, each answer computed or brute-forced ----------
def olympiad(n):
    i = n - 1
    out = []
    WORK = '<div class="work"></div>'

    # B1 working backwards
    x = [12, 9, 15, 26, 7, 14, 8, 30, 22, 6, 16, 11, 13, 18, 20, 24, 10, 25, 34, 9][i]
    t = i % 5
    if t == 0:
        b = 7; c = 2 * x + b
        out.append((f"I am thinking of a number. I <b>double</b> it and then <b>add {b}</b>. The answer is <b>{c}</b>. What is my number? {BOX}{WORK}", x, f"work backwards: {c} − {b} = {c - b}, {c - b} ÷ 2 = {x}"))
    elif t == 1:
        b = 6; c = 2 * (x + b)
        out.append((f"I am thinking of a number. I <b>add {b}</b> and then <b>double</b> the answer. I get <b>{c}</b>. What is my number? {BOX}{WORK}", x, f"{c} ÷ 2 = {c // 2}, {c // 2} − {b} = {x}"))
    elif t == 2:
        b = 5; c = 3 * x - b
        out.append((f"I am thinking of a number. I <b>multiply it by 3</b> and then <b>take away {b}</b>. The answer is <b>{c}</b>. What is my number? {BOX}{WORK}", x, f"{c} + {b} = {c + b}, {c + b} ÷ 3 = {x}"))
    elif t == 3:
        b = 9; c = x // 2 + b
        out.append((f"I am thinking of a number. I <b>halve</b> it and then <b>add {b}</b>. The answer is <b>{c}</b>. What is my number? {BOX}{WORK}", x, f"{c} − {b} = {c - b}, {c - b} × 2 = {x}"))
    else:
        b = 3; c = 4 * (x - b)
        out.append((f"I am thinking of a number. I <b>take away {b}</b> and then <b>multiply by 4</b>. I get <b>{c}</b>. What is my number? {BOX}{WORK}", x, f"{c} ÷ 4 = {c // 4}, {c // 4} + {b} = {x}"))

    # B2 shapes stand for numbers
    T, C, S, St = "&#9650;", "&#9679;", "&#9829;", "&#9733;"  # heart, not a filled square (looked like an answer box)
    eq = lambda lines: '<div style="font-size:15pt;margin:6px 0 2px;line-height:1.7">' + "<br>".join(lines) + "</div>"
    a, b = [(7, 5), (6, 9), (8, 3), (9, 4), (5, 8), (12, 4), (4, 7), (10, 6), (6, 2), (11, 3),
            (9, 6), (7, 8), (6, 7), (13, 5), (8, 9), (14, 9), (12, 5), (9, 8), (15, 7), (7, 11)][i]
    t = i % 5
    if t == 0:
        out.append((f"Each shape stands for a number." + eq([f"{T} + {T} = {2 * a}", f"{T} + {C} = {a + b}"]) + f"What number is {C}? {BOX}", b, f"{T} = {a}, so {C} = {a + b} − {a}"))
    elif t == 1:
        out.append((f"Each shape stands for a number." + eq([f"{S} + {S} + {S} = {3 * a}", f"{S} + {St} = {a + b}"]) + f"What number is {St}? {BOX}", b, f"{S} = {3 * a} ÷ 3 = {a}, {St} = {a + b} − {a}"))
    elif t == 2:
        out.append((f"Each shape stands for a number." + eq([f"{C} + {C} = {2 * a}", f"{C} &times; {T} = {a * b}"]) + f"What number is {T}? {BOX}", b, f"{C} = {a}, {T} = {a * b} ÷ {a}"))
    elif t == 3:
        out.append((f"Each shape stands for a number." + eq([f"{T} + {C} = {a + b}", f"{T} &minus; {C} = {a - b}"]) + f"What number is {T}? {BOX}{WORK}", a, f"try pairs that add to {a + b}: only {a} and {b} differ by {a - b}"))
    else:
        out.append((f"Each shape stands for a number." + eq([f"{St} + {St} = {2 * a}", f"{St} + {C} + {C} = {a + 2 * b}"]) + f"What number is {C}? {BOX}", b, f"{St} = {a}; {C} + {C} = {2 * b}, so {C} = {b}"))

    # B3 counting (brute-forced)
    counting = [
        ("Zoe has <b>3 T-shirts</b> and <b>4 pairs of shorts</b>. How many different outfits (one T-shirt and one pair of shorts) can she make?",
         len(list(product(range(3), range(4)))), "3 × 4 = 12"),
        ("<b>6 friends</b> meet at the park. Each friend shakes hands with every other friend <b>once</b>. How many handshakes are there?",
         len(list(combinations(range(6), 2))), "5 + 4 + 3 + 2 + 1 = 15"),
        ("How many different 2-digit numbers can you make using the digits <b>3, 5</b> and <b>8</b>? You can’t use a digit twice in the same number.",
         len(list(permutations("358", 2))), "35, 38, 53, 58, 83, 85"),
        ("How many different ways can you make <b>30c</b> using only <b>5c</b> and <b>10c</b> coins?",
         sum(1 for f in range(7) for t_ in range(4) if 5 * f + 10 * t_ == 30), "three 10c; two 10c + two 5c; one 10c + four 5c; six 5c"),
        ("Ana, Ben and Cal line up in a row for a photo. How many different orders can they stand in?",
         len(list(permutations("ABC"))), "ABC, ACB, BAC, BCA, CAB, CBA"),
        ("An ice cream shop has <b>4 flavours</b>. Lily chooses <b>2 different</b> flavours. How many different pairs can she choose?",
         len(list(combinations(range(4), 2))), "list them: AB, AC, AD, BC, BD, CD"),
        ("How many 2-digit numbers have digits that <b>add up to 6</b>? (For example, 24.)",
         sum(1 for v in range(10, 100) if sum(map(int, str(v))) == 6), "15, 24, 33, 42, 51, 60"),
        ("<b>5 players</b> are in a tennis competition. Every player plays every other player <b>once</b>. How many games are played?",
         len(list(combinations(range(5), 2))), "4 + 3 + 2 + 1 = 10"),
        ("Lucas writes all the numbers from <b>1 to 25</b>. How many times does he write the digit <b>2</b>?",
         "".join(map(str, range(1, 26))).count("2"), "2, 12, 20, 21, 22 (two 2s), 23, 24, 25"),
        ("How many squares of <b>any size</b> can you find in this 3 × 3 grid?<div class=\"fig\">" + square_grid_svg(3) + "</div>",
         sum((3 - s + 1) ** 2 for s in range(1, 4)), "9 small + 4 middle-sized (2×2) + 1 big = 14"),
        ("Ruby has <b>3 hats</b>, <b>2 scarves</b> and <b>2 pairs of gloves</b>. She wears one of each. How many different outfits can she make?",
         len(list(product(range(3), range(2), range(2)))), "3 × 2 × 2 = 12"),
        ("How many different 3-digit numbers can you make using the digits <b>1, 2</b> and <b>3</b>, using each digit once?",
         len(list(permutations("123"))), "123, 132, 213, 231, 312, 321"),
        ("<b>7 friends</b> each send a card to every other friend. How many cards are sent altogether?",
         len(list(permutations(range(7), 2))), "each friend sends 6 cards: 7 × 6 = 42"),
        ("How many different ways can you make <b>20c</b> using <b>5c</b>, <b>10c</b> and <b>20c</b> coins?",
         sum(1 for f in range(5) for t_ in range(3) for w in range(2) if 5 * f + 10 * t_ + 20 * w == 20), "20c; 10c + 10c; 10c + 5c + 5c; four 5c"),
        ("How many of the numbers from <b>1 to 50</b> have the digit <b>5</b> in them?",
         sum(1 for v in range(1, 51) if "5" in str(v)), "5, 15, 25, 35, 45, 50"),
        ("How many rectangles of <b>any size</b> can you find in this strip of 4 squares? (A square counts as a rectangle.)<div class=\"fig\">" + strip_svg(4) + "</div>",
         sum(4 - w + 1 for w in range(1, 5)), "4 of size 1, 3 of size 2, 2 of size 3, 1 of size 4: 4 + 3 + 2 + 1 = 10"),
        ("Mia writes all the numbers from <b>1 to 50</b>. How many times does she write the digit <b>3</b>?",
         "".join(map(str, range(1, 51))).count("3"), "3, 13, 23, 43 and 30–39 (33 has two 3s): 4 + 11 = 15"),
        ("How many 2-digit numbers have a tens digit that is <b>exactly 2 more</b> than the ones digit? (For example, 31.)",
         sum(1 for v in range(10, 100) if v // 10 == v % 10 + 2), "20, 31, 42, 53, 64, 75, 86, 97"),
        ("Ana, Ben, Cal and Dee line up. <b>Ana must be at the front.</b> How many different orders can they stand in?",
         sum(1 for p in permutations("ABCD") if p[0] == "A"), "Ana first, then Ben, Cal, Dee in any order: 6"),
        ("How many different ways can you choose <b>three different numbers</b> from 1, 2, 3, 4, 5 that add up to <b>9</b>?",
         sum(1 for c in combinations(range(1, 6), 3) if sum(c) == 9), "1 + 3 + 5 and 2 + 3 + 4"),
    ]
    text, ans, note = counting[i]
    out.append((text + f" {BOX}{WORK}", ans, note))

    # B4 legs / coins (brute-forced)
    lc = [("A farmer has some <b>chickens</b> and <b>cows</b>. There are <b>10 heads</b> and <b>28 legs</b>. How many cows are there?", 10, 28, 2, 4, "cows"),
          ("At the park there are some <b>bikes</b> (2 wheels) and <b>trikes</b> (3 wheels). There are <b>8</b> of them with <b>19 wheels</b>. How many trikes?", 8, 19, 2, 3, "trikes"),
          ("Tom has only <b>10c</b> and <b>20c</b> coins. He has <b>10 coins</b> worth <b>$1.50</b>. How many 20c coins does he have?", 10, 150, 10, 20, "20c coins"),
          ("In a jar there are some <b>spiders</b> (8 legs) and <b>beetles</b> (6 legs). There are <b>7 bugs</b> with <b>50 legs</b>. How many spiders?", 7, 50, 6, 8, "spiders"),
          ("A car park has <b>cars</b> (4 wheels) and <b>motorbikes</b> (2 wheels). There are <b>12</b> vehicles and <b>36 wheels</b>. How many cars?", 12, 36, 2, 4, "cars"),
          ("Ella has only <b>5c</b> and <b>10c</b> coins. She has <b>12 coins</b> worth <b>85c</b>. How many 10c coins does she have?", 12, 85, 5, 10, "10c coins"),
          ("In a yard there are some <b>ducks</b> and <b>dogs</b>. There are <b>9 animals</b> with <b>26 legs</b>. How many dogs?", 9, 26, 2, 4, "dogs"),
          ("A café has <b>tables</b> (4 legs) and <b>stools</b> (3 legs). There are <b>10</b> of them with <b>34 legs</b>. How many tables?", 10, 34, 3, 4, "tables"),
          ("Noah has only <b>$1</b> and <b>$2</b> coins. He has <b>11 coins</b> worth <b>$16</b>. How many $2 coins does he have?", 11, 16, 1, 2, "$2 coins"),
          ("In a basketball game Ava scored only <b>2-point</b> and <b>3-point</b> shots. She made <b>9 shots</b> and scored <b>22 points</b>. How many 3-point shots?", 9, 22, 2, 3, "3-point shots"),
          ("A farmer has some <b>chickens</b> and <b>cows</b>. There are <b>12 heads</b> and <b>34 legs</b>. How many cows are there?", 12, 34, 2, 4, "cows"),
          ("A car park has <b>motorbikes</b> (2 wheels) and <b>cars</b> (4 wheels). There are <b>10</b> vehicles and <b>28 wheels</b>. How many cars?", 10, 28, 2, 4, "cars"),
          ("Sam has only <b>20c</b> and <b>50c</b> coins. He has <b>8 coins</b> worth <b>$2.20</b>. How many 50c coins does he have?", 8, 220, 20, 50, "50c coins"),
          ("In a jar there are some <b>ants</b> (6 legs) and <b>spiders</b> (8 legs). There are <b>9 bugs</b> with <b>60 legs</b>. How many spiders?", 9, 60, 6, 8, "spiders"),
          ("Ella has only <b>$2 coins</b> and <b>$5 notes</b>. She has <b>9</b> of them worth <b>$27</b>. How many $5 notes does she have?", 9, 27, 2, 5, "$5 notes"),
          ("A room has <b>stools</b> (3 legs) and <b>chairs</b> (4 legs). There are <b>11</b> seats with <b>38 legs</b>. How many chairs?", 11, 38, 3, 4, "chairs"),
          ("Kai scored only <b>2-point</b> and <b>3-point</b> shots. He made <b>12 shots</b> and scored <b>29 points</b>. How many 3-point shots?", 12, 29, 2, 3, "3-point shots"),
          ("A paddock has <b>ducks</b> and <b>sheep</b>. There are <b>15 animals</b> with <b>44 legs</b>. How many sheep?", 15, 44, 2, 4, "sheep"),
          ("A shop has <b>tricycles</b> (3 wheels) and <b>go-karts</b> (4 wheels). There are <b>7</b> of them with <b>25 wheels</b>. How many go-karts?", 7, 25, 3, 4, "go-karts"),
          ("Omar has only <b>10c</b> and <b>50c</b> coins. He has <b>10 coins</b> worth <b>$2.20</b>. How many 50c coins does he have?", 10, 220, 10, 50, "50c coins")]
    text, cnt, total, lo_v, hi_v, what = lc[i]
    sols = [k for k in range(cnt + 1) if k * hi_v + (cnt - k) * lo_v == total]
    assert len(sols) == 1, (n, sols)
    k = sols[0]
    out.append((text + f" {BOX}{WORK}", k, f"if all {cnt} were the smaller kind: {cnt * lo_v}; each swap adds {hi_v - lo_v}; ({total} − {cnt * lo_v}) ÷ {hi_v - lo_v} = {k}"))

    # B5 logic (each brute-forced to a single answer)
    out.append(logic(i))

    # B6 number puzzle
    out.append(puzzle(i))
    return out


def unique(cands, what):
    assert len(cands) == 1, (what, cands)
    return cands[0]


def logic(i):
    if i == 0:
        ppl, sp = ["Mia", "Sam", "Zoe"], ["soccer", "swimming", "tennis"]
        sol = unique([dict(zip(ppl, p)) for p in permutations(sp) if dict(zip(ppl, p))["Mia"] != "tennis" and dict(zip(ppl, p))["Sam"] != "swimming" and dict(zip(ppl, p))["Zoe"] == "soccer"], i)
        return ("Mia, Sam and Zoe each play a different sport: <b>soccer</b>, <b>swimming</b> or <b>tennis</b>.<br>&bull; Zoe plays soccer.<br>&bull; Sam does not like getting wet.<br>&bull; Mia does not play tennis.<br>Which sport does Mia play? " + BOX,
                sol["Mia"], "Zoe soccer; Sam can’t swim so Sam plays tennis; Mia swims")
    if i == 1:
        ppl = ["Ella", "Finn", "Gus", "Hana"]
        sols = [p for p in permutations(ppl) if p[0] == "Hana" and p.index("Ella") < p.index("Finn") < p.index("Gus")]
        sol = unique(sols, i)
        return ("Four children ran a race.<br>&bull; Hana came first.<br>&bull; Ella finished before Finn.<br>&bull; Finn finished before Gus.<br>Who came <b>last</b>? " + BOX, sol[-1], "order: Hana, Ella, Finn, Gus")
    if i == 2:
        ppl = ["Tom", "Raj", "Sue", "Lily"]
        sols = [p for p in permutations(ppl) if p.index("Tom") < p.index("Raj") and p.index("Sue") < p.index("Tom") and p.index("Raj") < p.index("Lily")]  # tallest first
        sol = unique(sols, i)
        return ("&bull; Tom is taller than Raj but shorter than Sue.<br>&bull; Lily is shorter than Raj.<br>Who is the <b>second shortest</b>? " + BOX, sol[-2], "tallest to shortest: Sue, Tom, Raj, Lily")
    if i == 3:
        cols = ["red", "blue", "green"]
        sols = [p for p in permutations(cols) if p[1] == "red" and p[0] != "blue"]
        sol = unique(sols, i)
        return ("Three houses stand in a row: one is <b>red</b>, one is <b>blue</b> and one is <b>green</b>.<br>&bull; The red house is in the middle.<br>&bull; The blue house is not on the left.<br>What colour is the house on the <b>left</b>? " + BOX, sol[0], "red middle; blue must be on the right; green on the left")
    if i == 4:
        lou = 10
        kim = lou - 3
        jack = kim + 2
        return ("&bull; Lou is 10 years old.<br>&bull; Kim is 3 years younger than Lou.<br>&bull; Jack is 2 years older than Kim.<br>How old is Jack? " + BOX, jack, "Kim = 7, Jack = 9")
    if i == 5:
        ppl = ["Ari", "Ben", "Cat"]
        def truths(eater):
            return [eater == "Ben", eater != "Ben", eater != "Cat"]
        sol = unique([e for e in ppl if sum(truths(e)) == 1], i)
        return ("One of Ari, Ben and Cat ate the last cookie.<br>&bull; Ari says: “Ben ate it.”<br>&bull; Ben says: “I didn’t eat it.”<br>&bull; Cat says: “I didn’t eat it.”<br>Only <b>one</b> of them is telling the truth. Who ate the cookie? " + BOX + WORK,
                sol, "try each person: only when Cat ate it is exactly one statement (Ben’s) true")
    if i == 6:
        ppl = ["Amy", "Ben", "Cara", "Dan"]
        sols = [p for p in permutations(ppl) if p[0] == "Amy" and p[1] == "Dan" and abs(p.index("Cara") - p.index("Dan")) != 1]
        sol = unique(sols, i)
        return ("Amy, Ben, Cara and Dan sit in a row of 4 seats.<br>&bull; Amy sits at the left end.<br>&bull; Dan sits next to Amy.<br>&bull; Cara does not sit next to Dan.<br>Who sits at the <b>right end</b>? " + BOX, sol[-1], "Amy, Dan, Ben, Cara")
    if i == 7:
        fr = ["apple", "banana", "cherry"]
        sols = [dict(zip("ABC", p)) for p in permutations(fr)]
        sols = [s for s in sols if s["A"] != "apple" and s["B"] != "apple" and s["A"] != "banana"]
        sol = unique(sols, i)
        box = [k for k, v in sol.items() if v == "cherry"][0]
        return ("Boxes A, B and C hold an <b>apple</b>, a <b>banana</b> and a <b>cherry</b> (one in each).<br>&bull; The apple is not in box A or box B.<br>&bull; The banana is not in box A.<br>Which box has the cherry? " + BOX, box, "apple in C, banana in B, cherry in A")
    if i == 8:
        sol = unique([v for v in range(10, 100) if v // 10 + v % 10 == 9 and v // 10 == v % 10 + 3], i)
        return ("I am a 2-digit number. My digits add up to <b>9</b>. My tens digit is <b>3 more</b> than my ones digit. What number am I? " + BOX + WORK, sol, "6 + 3 = 9 and 6 is 3 more than 3")
    if i >= 10:
        return logic2(i)
    ppl = ["Pat", "Quinn", "Ruby", "Sol", "Tia"]
    sols = [p for p in permutations(ppl) if p[2] == "Pat" and p[1] == "Quinn" and p[4] == "Ruby" and p.index("Sol") < p.index("Quinn")]
    sol = unique(sols, i)
    return ("Five children stand in a line, one behind the other.<br>&bull; Pat is in the middle.<br>&bull; Quinn is just in front of Pat.<br>&bull; Ruby is at the back.<br>&bull; Sol is in front of Quinn.<br>Who is <b>just behind</b> Pat? " + BOX,
            sol[3], "front to back: Sol, Quinn, Pat, Tia, Ruby")


def logic2(i):
    """Logic puzzles for papers 11-20; each answer is brute-forced and must be unique."""
    W = '<div class="work"></div>'
    if i == 10:
        ppl, pets = ["Ava", "Ben", "Cy"], ["cat", "dog", "fish"]
        sols = [dict(zip(ppl, p)) for p in permutations(pets)]
        sols = [d for d in sols if d["Ava"] not in ("cat", "dog") and d["Ben"] == "dog"]
        return ("Ava, Ben and Cy each have a different pet: a <b>cat</b>, a <b>dog</b> or a <b>fish</b>.<br>&bull; Ava is allergic to fur.<br>&bull; Ben’s pet barks.<br>Which pet does Cy have? " + BOX,
                unique([d["Cy"] for d in sols], i), "Ava can’t have fur, so fish; Ben has the dog; Cy has the cat")
    if i == 11:
        ppl = ["Ann", "Bo", "Cid", "Dee", "Eve"]
        sols = [p for p in permutations(ppl) if p[4] == "Dee" and p[1] == "Eve" and p.index("Cid") < p.index("Ann") < p.index("Bo")]
        return ("Five children ran a race.<br>&bull; Dee came last.<br>&bull; Eve came second.<br>&bull; Cid finished before Ann.<br>&bull; Ann finished before Bo.<br>Who came <b>third</b>? " + BOX + W,
                unique([p[2] for p in sols], i), "order: Cid, Eve, Ann, Bo, Dee")
    if i == 12:
        ppl = ["Mia", "Leo", "Sam", "Zoe"]
        sols = [p for p in permutations(ppl) if p.index("Mia") < p.index("Leo") and p.index("Leo") < p.index("Sam") and p.index("Zoe") < p.index("Mia")]  # oldest first
        return ("&bull; Mia is older than Leo.<br>&bull; Sam is younger than Leo.<br>&bull; Zoe is older than Mia.<br>Who is the <b>second oldest</b>? " + BOX,
                unique([p[1] for p in sols], i), "oldest to youngest: Zoe, Mia, Leo, Sam")
    if i == 13:
        def signs(prize):
            return [prize == "A", prize != "B", prize != "A"]
        return ("A prize is hidden in box A, B or C. Each box has a sign.<br>&bull; Box A: “The prize is in this box.”<br>&bull; Box B: “The prize is not in this box.”<br>&bull; Box C: “The prize is not in box A.”<br>Only <b>one</b> sign is true. Which box has the prize? " + BOX + W,
                unique([b for b in "ABC" if sum(signs(b)) == 1], i), "try each box: only when the prize is in B is exactly one sign (C’s) true")
    if i == 14:
        return ("I am a number between 40 and 60. I am in the <b>6 times table</b>. My digits add up to <b>9</b>. What number am I? " + BOX + W,
                unique([v for v in range(41, 60) if v % 6 == 0 and v // 10 + v % 10 == 9], i), "6-times-table numbers: 42, 48, 54; only 5 + 4 = 9")
    if i == 15:
        ppl = ["Kim", "Lou", "Max", "Nat"]
        sols = [p for p in permutations(ppl) if p[3] == "Max" and abs(p.index("Kim") - p.index("Lou")) == 1 and abs(p.index("Lou") - 3) != 1 and p[0] != "Nat"]
        return ("Kim, Lou, Max and Nat sit in a row of 4 seats.<br>&bull; Max sits at the right end.<br>&bull; Kim sits next to Lou.<br>&bull; Lou does not sit next to Max.<br>&bull; Nat is not at the left end.<br>Who sits <b>next to Max</b>? " + BOX + W,
                unique(sorted({p[2] for p in sols}), i), "Nat must be in seat 3 (seat 2 would split Kim and Lou)")
    if i == 16:
        ppl, cols = ["Ann", "Bea", "Cal"], ["red", "blue", "green"]
        sols = [dict(zip(ppl, p)) for p in permutations(cols)]
        sols = [d for d in sols if d["Bea"] == "green" and d["Ann"] != "red"]
        return ("Ann, Bea and Cal wear a <b>red</b>, a <b>blue</b> and a <b>green</b> top.<br>&bull; Bea’s top is the colour of grass.<br>&bull; Ann does not wear red.<br>What colour is Cal’s top? " + BOX,
                unique([d["Cal"] for d in sols], i), "Bea green, Ann blue, Cal red")
    if i == 17:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        today = (days.index("Friday") + 1) % 7
        return ("Yesterday was <b>Friday</b>. What day will it be <b>3 days after tomorrow</b>? " + BOX + W,
                days[(today + 1 + 3) % 7], "today is Saturday, tomorrow is Sunday; 3 days after Sunday is Wednesday")
    if i == 18:
        gp = unique([g for g in range(1, 20) if g == 3 * 2], i)
        return ("&bull; A cat weighs the same as <b>3 rabbits</b>.<br>&bull; A rabbit weighs the same as <b>2 guinea pigs</b>.<br>How many guinea pigs weigh the same as one cat? " + BOX + W,
                gp, "each rabbit = 2 guinea pigs, so 3 rabbits = 3 × 2 = 6")
    ppl = ["Amy", "Ben", "Cara", "Dan", "Eli"]
    sols = [p for p in permutations(ppl) if p[4] == "Cara" and p[2] == "Dan" and p.index("Amy") < p.index("Ben") and p.index("Eli") == p.index("Amy") + 1]
    return ("Five children stand in a line, one behind the other.<br>&bull; Cara is at the back.<br>&bull; Dan is in the middle.<br>&bull; Amy is in front of Ben.<br>&bull; Eli is just behind Amy.<br>Who is <b>just in front of Cara</b>? " + BOX + W,
            unique([p[3] for p in sols], i), "front to back: Amy, Eli, Dan, Ben, Cara")


def puzzle(i):
    WORK = '<div class="work"></div>'
    if i >= 10:
        return puzzle2(i)
    if i == 0:
        return ("A fence is <b>20 m</b> long. There is a post every <b>5 m</b>, including a post at each end. How many posts are there? " + BOX + WORK, 20 // 5 + 1, "posts at 0, 5, 10, 15, 20 m")
    if i == 1:
        return ("What is 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10? <small>(Hint: pair up numbers that make 11.)</small> " + BOX + WORK, sum(range(1, 11)), "five pairs of 11 = 55")
    if i == 2:
        sq = [8, 1, 6, 3, 5, 7, 4, 9, 2]
        assert all(sum(sq[r * 3:r * 3 + 3]) == 15 for r in range(3)) and all(sum(sq[c::3]) == 15 for c in range(3))
        grid = [8, None, 6, 3, 5, 7, 4, "?", 2]
        return ("In this magic square, every row, column and diagonal adds up to the <b>same total</b>. The <b>empty</b> squares are for working out (you can fill them in if it helps). Write the number that goes in the <b>?</b> square in the answer box." + magic_html(grid) + BOX, 9, "row 2 is 3 + 5 + 7 = 15; top middle = 15 − 8 − 6 = 1; middle column 1 + 5 + ? = 15, so ? = 9")
    if i == 3:
        h, day = 0, 0
        while True:
            day += 1
            h += 3
            if h >= 10:
                break
            h -= 2
        return ("A snail climbs <b>3 m</b> up a <b>10 m</b> wall every day, but slides <b>2 m</b> back down every night. On which day does it reach the top? Day " + BOX + WORK, day, "after 7 days and nights it is at 7 m; on day 8 it climbs to 10 m")
    if i == 4:
        seq = [1, 3, 6, 10, 15]
        return ('What comes next? <div style="font-size:14pt;margin-top:4px">1, &nbsp;3, &nbsp;6, &nbsp;10, &nbsp;15, &nbsp;' + '<span class="box" style="min-width:18mm"></span></div><div class="work"></div>', seq[-1] + 6, "add 2, 3, 4, 5, then 6")
    if i == 5:
        return ("A clock chimes <b>once</b> at 1 o’clock, <b>twice</b> at 2 o’clock, and so on. How many chimes are there altogether from 1 o’clock to 6 o’clock? " + BOX + WORK, sum(range(1, 7)), "1 + 2 + 3 + 4 + 5 + 6")
    if i == 6:
        age = unique([L for L in range(8, 40) if L + 28 == 3 * L], i)
        return ("Lucas is <b>8</b> and his dad is <b>36</b>. How old will Lucas be when his dad is exactly <b>3 times</b> as old as him? " + BOX + WORK, age, "dad is always 28 years older; 14 and 42 (42 = 3 × 14)")
    if i == 7:
        return ("A book has pages numbered <b>1 to 30</b>. How many digits are printed altogether? " + BOX + WORK, len("".join(map(str, range(1, 31)))), "9 one-digit pages + 21 two-digit pages × 2 = 9 + 42")
    if i == 8:
        k = unique([v for v in range(1, 40) if v + (v + 1) + (v + 2) == 45], i)
        return ("Three numbers in a row (like 4, 5, 6) add up to <b>45</b>. What is the <b>biggest</b> number? " + BOX + WORK, k + 2, "14 + 15 + 16 = 45")
    return ("It takes <b>3 minutes</b> to saw through a log. How long does it take to cut a log into <b>5 pieces</b>? " + BOX + " minutes" + WORK, (5 - 1) * 3, "5 pieces need only 4 cuts: 4 × 3")


def puzzle2(i):
    W = '<div class="work"></div>'
    if i == 10:
        return ("A path is <b>30 m</b> long. There is a tree every <b>3 m</b>, including a tree at each end. How many trees are there? " + BOX + W, 30 // 3 + 1, "trees at 0, 3, 6, … 30 m: 10 gaps + 1 = 11")
    if i == 11:
        return ("What is 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 + 18 + 20? <small>(Hint: pair up numbers that make 22.)</small> " + BOX + W, sum(range(2, 21, 2)), "five pairs of 22 = 110")
    if i == 12:
        sq = [2, 7, 6, 9, 5, 1, 4, 3, 8]
        assert all(sum(sq[r * 3:r * 3 + 3]) == 15 for r in range(3)) and all(sum(sq[c::3]) == 15 for c in range(3))
        grid = [2, None, 6, None, 5, "?", 4, 3, 8]
        return ("In this magic square, every row, column and diagonal adds up to the <b>same total</b>. The <b>empty</b> squares are for working out (you can fill them in if it helps). Write the number that goes in the <b>?</b> square in the answer box." + magic_html(grid) + BOX + W, sq[5],
                "rows add to 15 (4 + 3 + 8); left column gives 9; 9 + 5 + ? = 15, so ? = 1")
    if i == 13:
        h, day = 0, 0
        while True:
            day += 1
            h += 4
            if h >= 12:
                break
            h -= 2
        return ("A frog is at the bottom of a <b>12 m</b> well. Each day it jumps up <b>4 m</b>, but each night it slips back <b>2 m</b>. On which day does it get out? Day " + BOX + W, day,
                "end of each night: 2, 4, 6, 8 m; on day 5 it jumps from 8 m to 12 m")
    if i == 14:
        seq = [2, 3, 5, 9, 17]
        assert all(seq[k + 1] == 2 * seq[k] - 1 for k in range(4))
        return ('What comes next? <div style="font-size:14pt;margin-top:4px">2, &nbsp;3, &nbsp;5, &nbsp;9, &nbsp;17, &nbsp;<span class="box" style="min-width:18mm"></span></div>' + W,
                2 * seq[-1] - 1, "double and take away 1 (or: the gaps double 1, 2, 4, 8, 16)")
    if i == 15:
        start = 12 * 60
        t = start + 1
        while not (len(set(f"{(t // 60 - 1) % 12 + 1}{t % 60:02d}")) == 1):
            t += 1
        return ("A digital clock shows <b>12:00</b>. How many minutes until it next shows a time where <b>all the digits are the same</b> (like 2:22)? " + BOX + " minutes" + W,
                t - start, "the next one is 1:11, which is 1 hour 11 minutes = 71 minutes later")
    if i == 16:
        age = unique([L for L in range(6, 40) if L + 24 == 4 * L], i)
        return ("Mia is <b>6</b> and her mum is <b>30</b>. How old will Mia be when her mum is exactly <b>4 times</b> as old as her? " + BOX + W, age,
                "mum is always 24 years older; at 8 and 32, 32 = 4 × 8")
    if i == 17:
        coins = [5, 10, 20, 50]
        sols = sorted({tuple(sorted(c, reverse=True)) for c in product(coins, repeat=3) if sum(c) == 50})
        sol = unique(sols, i)
        return ("Lucas has <b>4 coins</b> that add up to exactly <b>$1</b>. One of them is a <b>50c</b> coin. The coins are 5c, 10c, 20c or 50c. What are the other three coins? " + BOX + W,
                " + ".join(f"{c}c" for c in sol), "the other three make 50c: 20c + 20c + 10c is the only way with 3 coins")
    if i == 18:
        k = unique([v for v in range(1, 40) if v + (v + 1) == 37], i)
        return ("Two numbers that are next to each other (like 6 and 7) add up to <b>37</b>. What are the two numbers? " + BOX + W, f"{k} and {k + 1}", "37 − 1 = 36, 36 ÷ 2 = 18; 18 + 19 = 37")
    times = list(range(8 * 60, 9 * 60 + 1, 15))
    return ("A bus leaves every <b>15 minutes</b>, starting at <b>8:00 am</b>. How many buses leave from 8:00 am to 9:00 am (count both 8:00 and 9:00)? " + BOX + W, len(times),
            "8:00, 8:15, 8:30, 8:45, 9:00 = 5")


def warmup(n):
    """Six column sums for papers 11+: carrying, borrowing and subtracting across zeros."""
    rng = random.Random(9000 + n)
    W = []
    while True:  # carry in ones and tens
        a, b = rng.randint(235, 589), rng.randint(147, 389)
        if a % 10 + b % 10 >= 10 and (a // 10 % 10) + (b // 10 % 10) + 1 >= 10 and a + b < 1000:
            break
    W.append(([a, b], "+", a + b, "carry twice"))
    while True:  # 3-digit + 2-digit, carry into the hundreds
        a, b = rng.randint(462, 789), rng.randint(38, 97)
        if a % 10 + b % 10 >= 10 and (a // 10 % 10) + (b // 10) + 1 >= 10:
            break
    W.append(([a, b], "+", a + b, "carry twice"))
    while True:  # three numbers
        a, b, c = rng.randint(26, 68), rng.randint(27, 59), rng.randint(15, 48)
        if (a % 10 + b % 10 + c % 10) >= 10:
            break
    W.append(([a, b, c], "+", a + b + c, "add the ones first, then carry"))
    while True:  # borrow once
        a, b = rng.randint(452, 896), rng.randint(126, 389)
        if a % 10 < b % 10 and (a // 10 % 10) > (b // 10 % 10) and a - b > 100:
            break
    W.append(([a, b], "−", a - b, f"check: {a - b} + {b} = {a}"))
    while True:  # borrow twice
        a, b = rng.randint(512, 935), rng.randint(168, 489)
        if a % 10 < b % 10 and (a // 10 % 10) <= (b // 10 % 10) and a - b > 100:
            break
    W.append(([a, b], "−", a - b, f"check: {a - b} + {b} = {a}"))
    while True:  # across zero
        a = rng.choice([5, 6, 7, 8, 9]) * 100 + rng.choice([0, rng.randint(1, 6)])
        b = rng.randint(137, a - 120)
        if b % 10 > a % 10 and b // 10 % 10 > 0:
            break
    W.append(([a, b], "−", a - b, f"borrow across the zero; check: {a - b} + {b} = {a}"))
    for nums, op, ans, _ in W:
        assert ans == (sum(nums) if op == "+" else nums[0] - nums[1])
    return W


def colsum(nums, op):
    rows = [f"<div>{v}</div>" for v in nums[:-1]] + [f'<div><span class="op">{op}</span>{nums[-1]}</div>']
    return '<div class="colsum">' + "".join(rows) + '<div class="ansline"></div></div>'


def render(n):
    A = build(n)
    B = olympiad(n)
    na = len(A)
    W = warmup(n) if n >= 11 else []
    title = f"Year 3 Maths · Practice Paper {n}"
    tight = "<style>.work { height: 16mm; } .q { margin-bottom: 9px; } .q:last-of-type .work { height: 14mm; } .end { margin-top: 4px; break-before: avoid; } .colsum { font-size: 17pt; } .colsum .ansline { height: 10mm; } .warm { gap: 4px 18px; }</style>" if n >= 11 else ""
    parts_a = "".join(q(k + 1, h) for k, (h, _, _) in enumerate(A))
    parts_b = "".join(q(na + k + 1, h) for k, (h, _, _) in enumerate(B))
    rows = [(k + 1, a, note) for k, (_, a, note) in enumerate(A)] + [(na + k + 1, a, note) for k, (_, a, note) in enumerate(B)]
    tot = len(rows)
    wrows = [(f"W{k + 1}", ans, note) for k, (_, _, ans, note) in enumerate(W)]
    warm = ""
    if W:
        warm = ('<div class="part">Warm-up · Plus &amp; Minus &nbsp;<small>about 5 minutes · line up the columns · check with the opposite operation</small></div>'
                '<div class="warm">' + "".join(f'<div class="wcell"><div class="n wn">W{k + 1}</div>{colsum(nums, op)}</div>' for k, (nums, op, _, _) in enumerate(W)) + "</div>")
    key = (f'<div class="key"><h2>Answers — {title}</h2><div class="sub">For the parent. 1 mark per question ({tot} marks).</div>'
           '<table><tr><th>Q</th><th>Answer</th><th>How to get it / accept</th></tr>'
           + "".join(f'<tr><td>{k}</td><td class="a">{a}</td><td class="note">{note}</td></tr>' for k, a, note in wrows + rows)
           + '</table><div class="score"><b>Score:</b> ' + (f"Warm-up ____ / {len(W)} &nbsp;&nbsp; " if W else "")
           + f'Part A ____ / {na} &nbsp;&nbsp; Part B ____ / {len(B)} &nbsp;&nbsp; <b>Total ____ / {tot}</b> &nbsp;&nbsp; Time taken ______ min</div></div>')
    warm_rule = ('<li><b>Start with the Plus &amp; Minus warm-up</b> (not timed in the 45 minutes). Write each answer under the line, then check it.</li>' if W else "")
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="paper.css">{tight}</head><body>
<div class="cover"><div class="cover-top"><div><h1>{title}</h1><div class="sub">NAPLAN-style questions + Maths Olympiad challenge</div></div><div class="clock-badge">⏱ 45 minutes</div></div>
<div class="fields"><div>Name:</div><div>Date:</div><div>Start:</div><div>Finish:</div></div>
<ul class="rules">{warm_rule}<li>No calculator. Write your answers in the boxes, or fill in the circle ● for the right answer.</li><li>Part A should take about 30 minutes. Part B is a challenge — do your best!</li><li>In questions with = both sides must be equal. Work out the side you know first.</li></ul></div>
{warm}
<div class="part">Part A · NAPLAN-style &nbsp;<small>Questions 1–{na}</small></div>
{parts_a}
<div class="part">Part B · Olympiad Challenge &nbsp;<small>Questions {na + 1}–{tot} · think carefully!</small></div>
{parts_b}
<div class="end">⭐ End of paper — check your answers! ⭐</div>
{key}
</body></html>'''
    with open(os.path.join(OUT, f"year3-maths-paper{n}.html"), "w") as f:
        f.write(html)
    return rows


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in range(1, 21):
        rows = render(n)
        print(f"paper {n}: {len(rows)} questions")
        for k, a, note in rows:
            print(f"   {k:>2}. {a}   {note}")
