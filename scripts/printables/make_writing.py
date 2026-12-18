#!/usr/bin/env python3
"""Year 3 NAPLAN-style Writing prompts 1-10 (odd = narrative, even = persuasive).

Usage: python3 make_writing.py OUT_DIR
Writes OUT_DIR/year3-writing-promptN.html: prompt + planning page, two lined
writing pages and a parent checklist based (in simplified form) on the areas
the NAPLAN writing test marks. Prompts are original. Render with topdf.mjs.
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."

PROMPTS = [
    ("narrative", "The Mysterious Box",
     "One morning you open the front door and find a small wooden box on the doormat. Your name is written on the lid in gold letters. Inside, something is moving…",
     "Write a story about what is in the box and what happens next."),
    ("persuasive", "Should Kids Choose Their Own Bedtime?",
     "Some people think children should be allowed to decide when they go to bed. Others think parents should decide.",
     "What do you think? Write to persuade a reader to agree with you."),
    ("narrative", "The Door in the Tree",
     "At the bottom of the park there is a very old tree. Today, for the first time, you notice a tiny door in its trunk. It is slightly open.",
     "Write a story about what happens when you go through the door."),
    ("persuasive", "City or Country?",
     "Some people love living in a busy city. Other people would rather live in the quiet countryside.",
     "Which is the better place for a family to live? Write to convince a reader of your opinion."),
    ("narrative", "The Day Everything Went Backwards",
     "When you woke up this morning, the clock was ticking backwards. Then you noticed that other things were going backwards too…",
     "Write a story about this strange day."),
    ("persuasive", "A Longer Lunch Break",
     "Your school is thinking about making the lunch break 20 minutes longer, and finishing the school day 20 minutes later.",
     "Is this a good idea? Write to persuade the principal to agree with you."),
    ("narrative", "Lost and Found",
     "Something important has gone missing. It might be a pet, a favourite toy, a precious ring or something magical.",
     "Write a story about something that is lost and what happens as the characters try to find it."),
    ("persuasive", "Pocket Money for Chores",
     "Some families pay children pocket money for helping around the house. Other families think children should help without being paid.",
     "Should children be paid for doing chores? Write to persuade a reader."),
    ("narrative", "The Message in a Bottle",
     "While walking along the beach, you see a glass bottle half buried in the sand. Inside is a rolled-up piece of paper.",
     "Write a story about the message and where it leads you."),
    ("persuasive", "Books or Screens?",
     "Some people say reading a book is better for children than watching TV or playing on a tablet. Others disagree.",
     "Which is better for children: books or screens? Write to convince a reader of your opinion."),
]

THINK = {
    "narrative": ["Who are the characters? Where and when does the story happen?",
                  "What is the <b>problem</b> or exciting event?",
                  "How do the characters try to solve it?",
                  "How does the story end? How do the characters feel?"],
    "persuasive": ["Do you agree or disagree? Choose one side.",
                   "What are your <b>reasons</b>? Try to think of three.",
                   "What examples or facts can you use to back up each reason?",
                   "What might people on the other side say? How would you answer them?"],
}
REMEMBER = {
    "narrative": ["plan your story before you start writing",
                  "give your story a beginning, a middle and an end",
                  "use paragraphs — start a new one for each new part",
                  "describe what characters see, hear and feel",
                  "choose interesting words (not just <i>nice</i>, <i>good</i>, <i>said</i>)",
                  "check your spelling, capital letters and punctuation"],
    "persuasive": ["plan your writing before you start",
                   "say your opinion clearly in the introduction",
                   "write each reason in its own paragraph, with an example",
                   "use persuasive words: <i>I strongly believe, Firstly, Also, However, In conclusion</i>",
                   "finish with a conclusion that sums up your opinion",
                   "check your spelling, capital letters and punctuation"],
}
PLAN = {
    "narrative": [("Characters &amp; setting", "Who? Where? When?"), ("Problem", "What goes wrong or what exciting thing happens?"),
                  ("Events", "What happens next? Try to solve the problem."), ("Ending", "How is the problem solved? How do they feel?")],
    "persuasive": [("My opinion", "I think / I strongly believe …"), ("Reason 1 + example", ""), ("Reason 2 + example", ""),
                   ("Reason 3 + example", ""), ("Conclusion", "Sum up and say your opinion again.")],
}
# Simplified from the ten areas the NAPLAN writing test marks.
CHECK = {
    "narrative": [
        ("Audience", "Would a reader want to keep reading? Is it interesting?"),
        ("Structure", "Clear beginning (who/where), middle (a problem), and an ending that solves it."),
        ("Ideas", "Ideas are creative and developed, not just a list of events."),
        ("Characters &amp; setting", "Uses details to show what characters are like and where they are."),
        ("Vocabulary", "Uses precise, interesting words (e.g. <i>crept, gleaming, whispered</i>)."),
        ("Cohesion", "Ideas link together: <i>then, after that, suddenly, meanwhile</i>; pronouns are clear."),
        ("Paragraphs", "Starts a new paragraph for a new time, place, event or speaker."),
        ("Sentences", "Complete sentences; some longer ones joined with <i>because, when, but</i>."),
        ("Punctuation", "Capital letters and full stops; also question marks, commas, speech marks."),
        ("Spelling", "Most common words right; has a go at harder words."),
    ],
    "persuasive": [
        ("Audience", "Speaks to the reader and tries to win them over."),
        ("Structure", "Introduction with opinion → reasons → conclusion."),
        ("Ideas", "Gives several reasons and explains each with an example."),
        ("Persuasive language", "Uses words like <i>must, should, everyone knows, imagine if</i>; may answer the other side."),
        ("Vocabulary", "Uses precise, strong words (e.g. <i>essential, unfair, healthier</i>)."),
        ("Cohesion", "Ideas link together: <i>Firstly, Also, However, In conclusion</i>."),
        ("Paragraphs", "Each reason has its own paragraph."),
        ("Sentences", "Complete sentences; some longer ones joined with <i>because, so, although</i>."),
        ("Punctuation", "Capital letters and full stops; commas in lists; maybe a question or exclamation."),
        ("Spelling", "Most common words right; has a go at harder words."),
    ],
}

CSS = """
.prompt { border: 2.5px solid #111; border-radius: 10px; padding: 12px 16px; margin: 4px 0 10px; }
.prompt h2 { font-size: 20pt; margin: 0 0 6px; }
.prompt .stim { font-size: 13.5pt; line-height: 1.5; margin: 0 0 6px; }
.prompt .task { font-size: 13.5pt; font-weight: 700; margin: 0; }
.twocol { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 18px; font-size: 11pt; }
.twocol h4 { margin: 0 0 3px; font-size: 12pt; }
.twocol ul { margin: 0; padding-left: 18px; }
.plan { display: grid; gap: 6px; margin-top: 8px; }
.plan .cell { border: 1.6px solid #111; border-radius: 6px; padding: 4px 9px; }
.plan .cell b { font-size: 11.5pt; }
.plan .cell small { color: #555; }
.lines { break-before: page; }
.lines h3 { margin: 0 0 4px; font-size: 13pt; }
.wline { border-bottom: 1.2px solid #777; height: 10.2mm; }
.check { break-before: page; }
.check h2 { font-size: 16pt; margin: 0 0 2px; }
.check table { width: 100%; border-collapse: collapse; font-size: 10.5pt; margin-top: 6px; }
.check td, .check th { border: 1px solid #888; padding: 4px 6px; vertical-align: top; text-align: left; }
.check th { background: #e9e9e9; }
.check td.tick { width: 15mm; text-align: center; }
.tipbox { border: 1.6px solid #111; border-radius: 8px; padding: 7px 12px; margin-top: 10px; font-size: 10.5pt; }
"""


def render(k):
    kind, title, stim, task = PROMPTS[k - 1]
    label = "Narrative (story)" if kind == "narrative" else "Persuasive"
    head = f"Year 3 Writing · Prompt {k}"
    plan_h = "".join(f'<div class="cell" style="height:{21 if kind == "narrative" else 16}mm"><b>{t}</b> <small>{hint}</small></div>' for t, hint in PLAN[kind])
    lines = "".join('<div class="wline"></div>' for _ in range(24))
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{d}</td><td class=\"tick\"></td><td class=\"tick\"></td><td class=\"tick\"></td></tr>" for a, d in CHECK[kind])
    html = f'''<!doctype html><html><head><meta charset="utf-8"><title>{head}</title><link rel="stylesheet" href="paper.css"><style>{CSS}</style></head><body>
<div class="cover"><div class="cover-top"><div><h1>{head}</h1><div class="sub">NAPLAN-style writing · {label}</div></div><div class="clock-badge">⏱ 40 minutes</div></div>
<div class="fields"><div>Name:</div><div>Date:</div><div>Start:</div><div>Finish:</div></div>
<ul class="rules"><li>About 5 minutes to plan, 30 minutes to write, 5 minutes to check and fix.</li><li>Write in pencil or pen on the lined pages. You may cross out and change words.</li></ul></div>
<div class="prompt"><h2>{title}</h2><p class="stim">{stim}</p><p class="task">{task}</p></div>
<div class="twocol"><div><h4>Think about:</h4><ul>{"".join(f"<li>{t}</li>" for t in THINK[kind])}</ul></div>
<div><h4>Remember to:</h4><ul>{"".join(f"<li>{t}</li>" for t in REMEMBER[kind])}</ul></div></div>
<div class="part" style="margin-top:10px">Plan <small>· quick notes and ideas, not full sentences</small></div>
<div class="plan">{plan_h}</div>
<div class="lines"><h3>{title}</h3>{lines}</div>
<div class="lines"><h3>{title} <small style="font-weight:400">(continued)</small></h3>{lines}</div>
<div class="check"><h2>Parent checklist — {head}</h2><div class="sub">The real NAPLAN writing test marks these ten areas. This is a simplified version for practice at home, not an official score.</div>
<table><tr><th>Area</th><th>What to look for</th><th>Not yet</th><th>Getting there</th><th>Yes!</th></tr>{rows}</table>
<div class="tipbox"><b>Tips for going through it together:</b> start with two things that were done well. Then pick <b>one</b> area to improve next time (for example, paragraphs or speech marks) rather than fixing everything. Read the piece aloud together; children often hear missing words and full stops.
{"<br><b>Story tip:</b> a strong Year 3 story has one main problem that gets solved, and an ending that is not “and then I woke up”." if kind == "narrative" else "<br><b>Persuasive tip:</b> NAPLAN gives credit for answering the other side (e.g. “Some people say… However…”)."}</div>
</div>
</body></html>'''
    with open(os.path.join(OUT, f"year3-writing-prompt{k}.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k in range(1, len(PROMPTS) + 1):
        render(k)
        print("prompt", k, PROMPTS[k - 1][0], PROMPTS[k - 1][1])
