"""Shared helpers and SVG figures for the Year 3 maths papers (clocks, graphs, rulers, shapes...)."""
import math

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



def colsum(nums, op):
    rows = [f"<div>{v}</div>" for v in nums[:-1]] + [f'<div><span class="op">{op}</span>{nums[-1]}</div>']
    return '<div class="colsum">' + "".join(rows) + '<div class="ansline"></div></div>'


