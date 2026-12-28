"""Neat Writing & Spelling: ten 15-20 minute day sheets (2 pages for the child, 1 for the parent).

Usage: python3 make_neat.py OUT_DIR   (then topdf.mjs for each HTML file)

Every squashed, stretched or misspelt sentence is made from its correct sentence, so the answers always match.
"""
import os
import random
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = 20  # squares across the page

# rule: shown in the box. build: (question, answer). words: six to learn.
# mend: sentence whose spaces are broken. copy: sentence to copy. fix: correct sentence + {right: wrong}. dictate: read aloud.
DAYS = [
    dict(title="Change y to i, then add ly", rule="If a word ends in a consonant + <b>y</b>, change the <b>y</b> to <b>i</b> before you add <b>ly</b>.",
         show="lucky → luck<u>i</u> + ly → <b>luckily</b>",
         ask="Add <b>ly</b>. Remember to change the y!", build=[("lucky", "luckily"), ("happy", "happily"), ("easy", "easily"), ("angry", "angrily"), ("noisy", "noisily"), ("hungry", "hungrily")],
         words=["luckily", "happily", "easily", "angrily", "noisily", "hungrily"],
         mend="Luckily, my dog ran home before the rain.", copy="The baby laughed happily.",
         fix=("Luckily, I found my hat and put it on easily.", {"Luckily": "Luckely", "easily": "easyly"}),
         dictate=["Luckily, we got to the bus on time.", "The boy ate his lunch hungrily."]),
    dict(title="Keep the whole word, then add ly", rule="Write the <b>whole</b> first word. Then just add <b>ly</b>. Don’t add or lose any letters.",
         show="sudden + ly → <b>suddenly</b> &nbsp; (say it: sud – den – ly. There is no t!)",
         ask="Add <b>ly</b>.", build=[("sudden", "suddenly"), ("quick", "quickly"), ("slow", "slowly"), ("loud", "loudly"), ("safe", "safely"), ("kind", "kindly")],
         words=["suddenly", "quickly", "slowly", "loudly", "safely", "kindly"],
         mend="Suddenly, a big frog jumped out of the pond.", copy="We walked home slowly.",
         fix=("Suddenly, the bell rang loudly and we ran inside.", {"Suddenly": "Suddently", "loudly": "lowdly"}),
         dictate=["Suddenly, the lights went out.", "Mum quickly found a torch."]),
    dict(title="Words don’t end in just v", rule="English words almost never end in <b>v</b>. Put an <b>e</b> after it. Take the <b>e</b> off again when you add <b>ing</b>.",
         show="ha<u>ve</u> → hav + ing → <b>having</b>",
         ask="Take off the <b>e</b>, then add <b>ing</b>.", build=[("have", "having"), ("give", "giving"), ("love", "loving"), ("live", "living"), ("move", "moving"), ("save", "saving")],
         words=["have", "having", "give", "giving", "live", "moving"],
         mend="We have two cats and they love to sleep.", copy="I am having a great day.",
         fix=("I have a new kite and I am giving it to Sam.", {"have": "hav", "giving": "giveing"}),
         dictate=["We are having pizza for dinner.", "Can you give me a big slice?"]),
    dict(title="Drop the e, then add ing", rule="If a word ends in a quiet <b>e</b>, take the <b>e</b> off before you add <b>ing</b>.",
         show="make → mak + ing → <b>making</b>",
         ask="Take off the <b>e</b>, then add <b>ing</b>.", build=[("make", "making"), ("write", "writing"), ("ride", "riding"), ("smile", "smiling"), ("take", "taking"), ("hope", "hoping")],
         words=["making", "writing", "riding", "smiling", "taking", "hoping"],
         mend="Dad was making a cake while Mum was writing a card.", copy="She is riding a red bike.",
         fix=("I am writing a story and Mia is taking a photo.", {"writing": "writeing", "taking": "takeing"}),
         dictate=["I am hoping to win the race.", "Everyone was smiling at me."]),
    dict(title="Double the last letter", rule="Short word with <b>one vowel</b> and <b>one last consonant</b>? Double the last letter before <b>ing</b> or <b>ed</b>.",
         show="run → ru<u>nn</u> + ing → <b>running</b>",
         ask="Double the last letter, then add the ending.", build=[("run + ing", "running"), ("stop + ed", "stopped"), ("swim + ing", "swimming"), ("sit + ing", "sitting"), ("clap + ed", "clapped"), ("plan + ed", "planned")],
         words=["running", "stopped", "swimming", "sitting", "clapped", "planned"],
         mend="The boys stopped running when the coach clapped.", copy="We went swimming today.",
         fix=("Ben was sitting down when the train stopped.", {"sitting": "siting", "stopped": "stoped"}),
         dictate=["We planned a trip to the beach.", "I was running on the sand."]),
    dict(title="Rule mix-up", rule="Which rule does the word need? <b>1</b> change y to i &nbsp; <b>2</b> just add it &nbsp; <b>3</b> drop the e &nbsp; <b>4</b> double the last letter.",
         show="Look at the <b>end</b> of the first word. It tells you which rule to use.",
         ask="Choose the right rule each time.", build=[("lucky + ly", "luckily"), ("sudden + ly", "suddenly"), ("have + ing", "having"), ("hop + ing", "hopping"), ("noisy + ly", "noisily"), ("drive + ing", "driving")],
         words=["luckily", "suddenly", "having", "hopping", "noisily", "driving"],
         mend="Suddenly, the bunny stopped hopping and sat still.", copy="Luckily, Nan was driving slowly in the rain.",
         fix=("Suddenly, we saw a dog having a bath and barking noisily.", {"Suddenly": "Suddently", "having": "haveing", "noisily": "noisely"}),
         dictate=["Luckily, I was having fun.", "Suddenly, it began to rain."]),
    dict(title="Change y to i for ed and es", rule="If a word ends in a consonant + <b>y</b>, change the <b>y</b> to <b>i</b> before <b>ed</b> or <b>es</b>.",
         show="cry → cr<u>i</u> + ed → <b>cried</b> &nbsp; &nbsp; baby → bab<u>i</u> + es → <b>babies</b>",
         ask="Change the y, then add the ending.", build=[("try + ed", "tried"), ("carry + ed", "carried"), ("hurry + ed", "hurried"), ("story + es", "stories"), ("baby + es", "babies"), ("puppy + es", "puppies")],
         words=["tried", "carried", "hurried", "stories", "babies", "puppies"],
         mend="Pop carried the puppies to their warm bed.", copy="Dad tells us funny stories every night.",
         fix=("I hurried home and tried to open the door.", {"hurried": "hurryed", "tried": "tryed"}),
         dictate=["The babies cried all night.", "I tried to read them two stories."]),
    dict(title="Sounds the same, spelt differently", rule="<b>there</b> = a place (or “there is”) &nbsp; <b>their</b> = belongs to them<br><b>they’re</b> = they are<br><b>to</b> = going to &nbsp; <b>too</b> = also, or too much &nbsp; <b>two</b> = 2",
         show="<b>Here</b> is hiding in t<u>here</u>. Both are about places.",
         ask="Write <b>there, their, they’re, to, too</b> or <b>two</b>.", wide=True,
         build=[("Put the bag over ____.", "there"), ("The girls lost ____ hats.", "their"), ("I think ____ very tired.", "they’re"), ("We went ____ the park.", "to"), ("I want to come ____!", "too"), ("A bike has ____ wheels.", "two")],
         words=["there", "their", "they’re", "to", "too", "two"],
         mend="They put their two bags over there.", copy="My two friends want to come too.",
         fix=("There are two ducks and their nest is too small.", {"two": "too", "their": "there", "too": "to"}),
         dictate=["Their dog ran to the park.", "There were two cats there too."]),
    dict(title="Tricky words to know by heart", rule="Some words don’t follow the rules. Find the <b>tricky part</b> and remember it.",
         show="A fri<u>end</u> is there to the <b>end</b>. &nbsp; <b>b</b>e<b>c</b>ause: <b>b</b>ig <b>e</b>lephants <b>c</b>an <b>a</b>lways <b>u</b>nderstand <b>s</b>mall <b>e</b>lephants",
         ask="Find the word in Part 2, then write the whole word.", build=[("s _ _ d", "said"), ("fr _ _ nd", "friend"), ("bec _ _ se", "because"), ("p _ _ ple", "people"), ("c _ _ ld", "could"), ("ag _ _ n", "again")],
         words=["said", "friend", "because", "people", "could", "again"],
         mend="My friend was happy because we could play again.", copy="Some people said they could hear a lion.",
         fix=("My friend said he could not come because he was sick.", {"friend": "freind", "said": "sed", "because": "becos"}),
         dictate=["My friend said hello to me.", "I waved because I could see her."]),
    dict(title="Show what you know", rule="You have learned a lot of rules! Say each word slowly, think about its <b>ending</b>, then write it.",
         show="Write it. Look at it. Does it <b>look</b> right? If not, try it another way.",
         ask="Add the ending. Choose the right rule.", build=[("happy + ly", "happily"), ("quick + ly", "quickly"), ("give + ing", "giving"), ("swim + ing", "swimming"), ("carry + ed", "carried"), ("smile + ing", "smiling")],
         words=["happily", "quickly", "giving", "swimming", "carried", "smiling"],
         mend="Luckily, my friend was having a party and invited me.", copy="We hurried home because it was raining.",
         fix=("Suddenly, my friend stopped running and said hello.", {"Suddenly": "Suddently", "stopped": "stoped", "said": "sed"}),
         dictate=["Suddenly, we saw two puppies.", "Luckily, they were having fun."]),
]

CSS = """
.pg { break-after: page; } .pg:last-child { break-after: auto; }
.rulebox { border: 2.5px solid #111; border-radius: 10px; padding: 8px 14px; margin: 0 0 8px; font-size: 13pt; }
.rulebox .show { margin-top: 4px; font-size: 14pt; }
.build { display: grid; grid-template-columns: 1fr 1fr; gap: 3px 22px; }
.build div { display: flex; align-items: flex-end; gap: 8px; height: 11.5mm; font-size: 13.5pt; white-space: nowrap; }
.build i { flex: 1; border-bottom: 1.4px solid #444; height: 9mm; }
.build.wide i { flex: 0 0 24mm; margin-left: auto; }
.lsc { width: 100%; border-collapse: collapse; table-layout: fixed; }
.lsc td, .lsc th { border: 1.4px solid #555; text-align: left; padding: 2px 9px; }
.lsc th { background: #e9e9e9; font-size: 10.5pt; line-height: 1.25; } .lsc td { height: 15.5mm; } .lsc td:first-child { font-size: 15pt; font-weight: 700; }
.sq { display: grid; grid-template-columns: repeat(20, 8.9mm); margin-bottom: 1.5mm; }
.sq.copyrow { margin-bottom: 4.5mm; }
.sq span { height: 9.5mm; border: 1px solid #999; margin: 0 -1px 0 0; display: flex; align-items: center; justify-content: center; font-size: 15pt; }
.sq span.gap2 { background: #d2d2d2; }
.hw { height: 12.6mm; }
.selfcheck span { white-space: nowrap; margin-right: 12px; }
.muddle { font-size: 16pt; border: 1.4px dashed #111; border-radius: 6px; padding: 6px 12px; margin: 3px 0; line-height: 1.6; white-space: pre-wrap; }
.model { font-size: 16pt; word-spacing: 5px; margin: 2px 0; }
.selfcheck { border: 1.6px solid #111; border-radius: 8px; padding: 5px 12px; margin-top: 9px; font-size: 11.5pt; }
.ans td { font-size: 11.5pt; padding: 6px 9px !important; } .ans td:first-child { width: 42mm !important; text-align: left !important; }
.dict { border: 2.5px solid #111; border-radius: 10px; padding: 8px 14px; margin: 10px 0; font-size: 15pt; }
.dict small { font-size: 11pt; }
"""


def wrap(sentence):
    rows, row = [], ""
    for w in sentence.split():
        if row and len(row) + 1 + len(w) > COLS:
            rows.append(row)
            row = w
        else:
            row = f"{row} {w}".strip()
    return rows + [row]


def squares(sentence):
    out = ""
    for row in wrap(sentence):
        model = "".join(f'<span class="gap2"></span>' if c == " " else f"<span>{c}</span>" for c in row)
        blank = "".join(f'<span class="{"gap2" if c == " " else ""}"></span>' for c in row)
        out += f'<div class="sq">{model}</div><div class="sq copyrow">{blank}</div>'
    return out


def muddle(sentence, n):
    """Wrong gaps: some words squashed together, two long words split. Letters never change."""
    rng = random.Random(n)
    words = sentence.split()
    long = [i for i, w in enumerate(words) if len(re.sub(r"\W", "", w)) >= 4]
    split = set(rng.sample(long, 2))
    out, joined = "", 0
    for i, w in enumerate(words):
        out += w[:2] + "   " + w[2:] if i in split else w
        if i < len(words) - 1:
            glue = joined < 2 and rng.random() < 0.75
            joined = joined + 1 if glue else 0
            out += "" if glue else "  "
    assert out.replace(" ", "") == sentence.replace(" ", "")
    return out


def misspell(sentence, wrong):
    out = " ".join(re.sub(r"^\w+", lambda m: wrong.get(m[0], m[0]), w) for w in sentence.split())
    changed = sum(a != b for a, b in zip(out.split(), sentence.split()))
    assert changed == len(wrong), (sentence, out)
    return out


def hw(n):
    return '<div class="hw"></div>' * n


def render(n, d):
    head = f"Neat Writing &amp; Spelling · Day {n}"
    build = "".join(f"<div>{q}{'' if d.get('wide') else ' →'} <i></i></div>" for q, _ in d["build"])
    rows = "".join(f"<tr><td>{w}</td><td></td><td></td><td></td></tr>" for w in d["words"])
    fixed, wrong = d["fix"]
    if n <= 5:
        copy = ('<div class="part">4 · Copy it in the squares <small>· one letter in each square; leave the grey squares empty</small></div>' + squares(d["copy"]))
    else:
        copy = (f'<div class="part">4 · Copy it neatly <small>· leave one finger space after every word</small></div><div class="model">{d["copy"]}</div>' + hw(2))
    count = {2: "two", 3: "three"}[len(wrong)]
    pairs = ", ".join(f"{b} → <b>{a}</b>" for a, b in wrong.items())
    html = f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><title>Neat Writing and Spelling Day {n}</title><link rel="stylesheet" href="paper.css"><style>{CSS}</style></head><body>
<div class="pg"><div class="cover"><div class="cover-top"><div><h1>{head}</h1><div class="sub">{d["title"]}</div></div><div class="clock-badge">⏱ 15–20 minutes</div></div>
<div class="fields" style="grid-template-columns:2fr 1fr"><div>Name:</div><div>Date:</div></div></div>
<div class="rulebox"><b>Today’s rule:</b> {d["rule"]}<div class="show">{d["show"]}</div></div>
<div class="part">1 · {"Choose the word" if d.get("wide") else "Build the word"} <small>· {d["ask"]}{"" if n in (8, 9) else " Cover Part 2 first!"}</small></div><div class="build{" wide" if d.get("wide") else ""}">{build}</div>
<div class="part">2 · Look, say, cover, write, check <small>· cover the word with your hand before you write it</small></div>
<table class="lsc"><tr><th>Look and say</th><th>Write it today</th><th>In 2 days</th><th>Next week</th></tr>{rows}</table></div>
<div class="pg"><div class="part" style="margin-top:0">3 · Mend the spaces <small>· draw a line | between the words, then write the sentence neatly</small></div>
<div class="muddle">{muddle(d["mend"], n)}</div>{hw(2)}
{copy}
<div class="part">5 · Fix the spelling <small>· {count} words are wrong: circle them, then write the sentence correctly</small></div>
<div class="muddle">{misspell(fixed, wrong)}</div>{hw(2)}
<div class="part">6 · Listen and write <small>· a grown-up reads two sentences to you</small></div>{hw(4)}
<div class="selfcheck"><b>Check my work:</b> <br><span>☐ a finger space between words</span> <span>☐ letters in a word close together</span><br><span>☐ capitals and full stops</span> <span>☐ a star next to my neatest sentence</span></div></div>
<div class="pg key" style="break-before:auto"><h2>For the grown-up — Day {n}</h2><div class="sub">Keep this page. Don’t show it before Part 6.</div>
<div class="dict"><b>Part 6: read these aloud</b><br>1. {d["dictate"][0]}<br>2. {d["dictate"][1]}<br><small>Read the whole sentence, then a few words at a time, then the whole sentence again.</small></div>
<table class="ans"><tr><th>Part</th><th>Answer</th></tr>
<tr><td>1 Words</td><td>{", ".join(a for _, a in d["build"])}</td></tr>
<tr><td>3 Mend the spaces</td><td>{d["mend"]}</td></tr>
<tr><td>5 Fix the spelling</td><td>{fixed}<br>{pairs}</td></tr></table>
<div class="score"><b>How to help</b><br>• <b>Spacing:</b> use a popstick or a finger after each word. Say: “Letters in a word are close friends. Words need a finger of space.”<br>
• <b>Spelling:</b> if a word is wrong, ask “What does today’s rule say?” before you give the answer. Have the word written again once, not ten times.<br>
• <b>Come back to it:</b> use the “In 2 days” and “Next week” columns in Part 2. Fold the paper so earlier answers are hidden.<br>
• <b>Praise first:</b> point to the best-spaced sentence before you fix anything. It’s fine to do page 1 one day and page 2 the next.</div></div>
</body></html>'''
    open(os.path.join(sys.argv[1], f"neat-writing-day{n}.html"), "w").write(html)


if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    shutil.copy(os.path.join(HERE, "paper.css"), sys.argv[1])
    for i, day in enumerate(DAYS, 1):
        render(i, day)
