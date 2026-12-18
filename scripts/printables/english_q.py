"""Question constructors shared by the Year 3 English content files.

M(text, options, correct_index)          multiple choice
B(text, answer)                          short answer box ({box} marks an inline box)
L(text, answer)                          answer on two lines
TF(text, [(statement, True/False)])      true / false table
SEQ(text, [events in the right order])   number the events 1-n (shown shuffled)
MATCH(text, [(word, meaning)])           match left to right (right side shown shuffled)
SORT(text, {heading: [words]})           sort the words into a table
CLOZE(instruction, passage with [1] [2]..., bank, answers)  fill the gaps from a word bank
PROOF(instruction, paragraph, [corrections])                find and fix the mistakes
S(sentence with [wrong], right)          spelling: the underlined word is wrong
Add ext=True to mark a ★ challenge question.
"""


def M(text, opts, ans, note="", ext=False):
    return dict(kind="mc", text=text, opts=list(opts), ans=ans, note=note, ext=ext)


def B(text, ans, note="", wide=False, ext=False):
    return dict(kind="box", text=text, answer=ans, note=note, wide=wide, ext=ext)


def L(text, ans, note="", ext=False):
    return dict(kind="lines", text=text, answer=ans, note=note, ext=ext)


def TF(text, statements, note="", ext=False):
    return dict(kind="tf", text=text, statements=statements, note=note, ext=ext)


def SEQ(text, events, note="", ext=False):
    return dict(kind="seq", text=text, events=events, note=note, ext=ext)


def MATCH(text, pairs, note="", ext=False):
    return dict(kind="match", text=text, pairs=pairs, note=note, ext=ext)


def SORT(text, groups, note="", ext=False):
    return dict(kind="sort", text=text, groups=groups, note=note, ext=ext)


def CLOZE(text, passage, bank, answers, note="", ext=False):
    assert all(a in bank for a in answers) and len(set(bank)) == len(bank), answers
    return dict(kind="cloze", text=text, passage=passage, bank=bank, answers=answers, note=note, ext=ext)


def PROOF(text, passage, fixes, note="", ext=False):
    return dict(kind="proof", text=text, passage=passage, fixes=fixes, note=note, ext=ext)


def S(sentence, right):
    return dict(kind="spell", text=sentence, answer=right, note="", ext=False)
