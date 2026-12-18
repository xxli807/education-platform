"""Render papers to PDF and tighten spacing where a paper ends on an almost empty page.

Usage: python3 fit_pdfs.py maths|english OUT_DIR [first last]
Needs PLAYWRIGHT (see topdf.mjs) and pymupdf (import fitz).
"""
import json
import os
import subprocess
import sys

import fitz

kind, out = sys.argv[1], sys.argv[2]
first, last = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 20)
gen = {"maths": "make_maths.py", "english": "make_english.py"}[kind]
label = {"maths": "Year 3 Maths", "english": "Year 3 English"}[kind]
here = os.path.dirname(os.path.abspath(__file__))
cfile = os.path.join(out, "compact.json")
levels = {}


def render(ns):
    json.dump({str(k): v for k, v in levels.items()}, open(cfile, "w"))
    subprocess.run([sys.executable, os.path.join(here, gen), out], check=True, stdout=subprocess.DEVNULL)
    procs = [subprocess.Popen(["node", os.path.join(here, "topdf.mjs"), os.path.join(out, f"year3-{kind}-paper{n}.html"),
                               os.path.join(out, f"year3-{kind}-paper{n}.pdf"), f"{label} · Paper {n}"], stdout=subprocess.DEVNULL) for n in ns]
    for p in procs:
        p.wait()


def sparse(n):
    """True if the last question page (the page before the answer key) is almost empty."""
    d = fitz.open(os.path.join(out, f"year3-{kind}-paper{n}.pdf"))
    words = [len(p.get_text().split()) for p in d]
    k = next(i for i, p in enumerate(d) if "Answers —" in p.get_text())
    return words[k - 1] < 80, words


todo = list(range(first, last + 1))
render(todo)
for level in (1, 2, 3):
    todo = [n for n in todo if sparse(n)[0]]
    if not todo:
        break
    for n in todo:
        levels[n] = level
    render(todo)
for n in range(first, last + 1):
    bad, words = sparse(n)
    print(f"paper {n:>2}: {len(words)} pages {words}{'  <-- still sparse' if bad else ''}" + (f"  (compact {levels[n]})" if n in levels else ""))
