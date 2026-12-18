"""Extension (★) puzzle bank: working backwards, symbols, counting, legs/coins, logic, number puzzles.

Every answer is computed or brute-forced (with uniqueness asserts). pool() returns all
items as (html, answer, note); the papers pick from it without repeats.
"""
from itertools import combinations, permutations, product

from figures import BOX, WORK, magic_html, square_grid_svg, strip_svg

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



def pool():
    """All puzzles from the original sets 3-20 (sets 1-2 were already used by Lucas)."""
    items = []
    for n in range(3, 21):
        items += olympiad(n)
    return items
