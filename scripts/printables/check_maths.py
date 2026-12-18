"""Sanity checks for the generated maths papers: run after make_maths.py changes."""
import random
import re
from fractions import Fraction

import make_maths as M

COIN = {"5c": 5, "10c": 10, "20c": 20, "50c": 50, "$1": 100, "$2": 200}
problems = 0


def bad(n, k, msg):
    global problems
    problems += 1
    print(f"paper {n} Q{k}: {msg}")


used = set()
for n in range(1, 21):
    fmt = M.FORMATS[n % 4]
    rng = random.Random(7000 + n)
    ctx = M.make_ctx(n)
    parts = {"naplan": M.naplan, "mixed": M.mixed, "adventure": lambda *a: M.adventure(*a)[0], "speed": M.speed}[fmt](n, rng, ctx, used)
    k = 0
    for part in parts:
        qs = part[1] if part[0] != "speed" else part[1]
        for q in qs:
            k += 1
            st = q["style"]
            if st == "mc":
                o = q["opts"]
                if q["answer"] not in o:
                    bad(n, k, f"answer {q['answer']} not in {o}")
                if len(set(o)) != len(o) or len(o) < 3:
                    bad(n, k, f"options {o}")
                if all(re.fullmatch(r"\d+/\d+", x) for x in o):
                    v = Fraction(*map(int, q["answer"].split("/")))
                    if sum(Fraction(*map(int, x.split("/"))) == v for x in o) != 1:
                        bad(n, k, f"equal fractions {o}")
                if all(re.fullmatch(r"(\$\d|\d+c)( \+ (\$\d|\d+c))*", x) for x in o):
                    sums = [sum(COIN[c] for c in x.split(" + ")) for x in o]
                    t = re.search(r"exactly <b>(\$?[\d.]+c?)</b>", q["text"]).group(1)
                    tv = int(round(float(t[1:]) * 100)) if t.startswith("$") else int(t[:-1])
                    if sums.count(tv) != 1 or sums[o.index(q["answer"])] != tv:
                        bad(n, k, f"coins {o} target {t}")
            if st == "tf":
                exp = ", ".join("True" if b else "False" for _, b in q["statements"])
                if exp != q["answer"]:
                    bad(n, k, "tf key")
            if st == "order":
                if sorted(q["answer"].split(", ")) != sorted(q["items"]):
                    bad(n, k, "order items")
            if st == "match":
                if len(set(re.findall(r"→ ([A-D])", q["answer"]))) != len(q["left"]):
                    bad(n, k, "match key")
            if "{box}" in q["text"] and st not in ("short",):
                bad(n, k, "stray {box}")
            if re.search(r"\b(she|he|her|his)\b", re.sub("<[^>]+>", "", q["text"]), re.I) and not any(w in q["text"] for w in ("Mia", "Zoe", "Ruby", "Ella", "Lily", "Ava", "Ana")):
                bad(n, k, "pronoun check: " + re.sub("<[^>]+>", "", q["text"])[:80])
print("problems:", problems)
