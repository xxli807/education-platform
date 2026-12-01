// The Code Monkey language: a tiny CodeMonkey-style language for kids.
//
//   step 3            move forward 3 squares (just `step` means 1)
//   turn left         turn on the spot
//   turn right
//   4.times ->        repeat the lines pushed in (indented) under it
//     step 2
//     turn left
//   # a comment       ignored
//
// `compile` turns the code into a flat list of moves; `simulate` plays them
// on a level and records every frame for the board animation.

export type Dir = 'N' | 'E' | 'S' | 'W';

export interface Pos {
  x: number;
  y: number;
}

export interface LevelMap {
  cols: number;
  rows: number;
  start: Pos & { dir: Dir };
  bananas: Pos[];
  rocks: Pos[];
}

/** One unit of movement, tagged with the line it came from (1-based). */
export type Action =
  | { kind: 'step'; line: number }
  | { kind: 'turn'; side: 'left' | 'right'; line: number };

export interface CodeError {
  line: number;
  message: string;
}

export type CompileResult =
  | { ok: true; actions: Action[]; lineCount: number }
  | { ok: false; error: CodeError };

const MAX_STEPS = 30;
const MAX_TIMES = 20;
// Stops runaway code like 20.times -> 20.times -> step 30 from freezing the page.
const MAX_ACTIONS = 600;

const COMMANDS = ['step', 'turn left', 'turn right', 'times'];

interface Line {
  n: number;
  indent: number;
  text: string;
}

type Stmt =
  | { kind: 'step'; count: number; line: number }
  | { kind: 'turn'; side: 'left' | 'right'; line: number }
  | { kind: 'times'; count: number; body: Stmt[]; line: number };

class CodeErrorThrow extends Error {
  constructor(
    public line: number,
    message: string
  ) {
    super(message);
  }
}

/** Lines that hold code (no blanks, no comments), with their indentation. */
function codeLines(code: string): Line[] {
  return code
    .replace(/\t/g, '  ')
    .split('\n')
    .map((raw, i) => {
      const text = raw.replace(/#.*$/, '').trimEnd();
      return { n: i + 1, indent: text.length - text.trimStart().length, text };
    })
    .filter(l => l.text.trim() !== '')
    .map(l => ({ ...l, text: l.text.trim().replace(/\s+/g, ' ') }));
}

/** How many lines of code Lucas wrote (used for the stars). */
export function countCodeLines(code: string): number {
  return codeLines(code).length;
}

function editDistance(a: string, b: string): number {
  const d = Array.from({ length: a.length + 1 }, (_, i) =>
    Array.from({ length: b.length + 1 }, (_, j) =>
      i === 0 ? j : j === 0 ? i : 0
    )
  );
  for (let i = 1; i <= a.length; i++) {
    for (let j = 1; j <= b.length; j++) {
      d[i][j] = Math.min(
        d[i - 1][j] + 1,
        d[i][j - 1] + 1,
        d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)
      );
    }
  }
  return d[a.length][b.length];
}

function unknownCommand(text: string, line: number): CodeErrorThrow {
  const word = text.split(' ').slice(0, 2).join(' ').toLowerCase();
  const guess = COMMANDS.map(c => ({
    c,
    d: editDistance(word.slice(0, c.length + 1), c),
  })).sort((a, b) => a.d - b.d)[0];
  const hint =
    guess.d <= 2
      ? ` Did you mean “${guess.c === 'times' ? '3.times ->' : guess.c}”?`
      : '';
  return new CodeErrorThrow(line, `The monkey doesn't know “${text}”.${hint}`);
}

function parseBlock(lines: Line[], start: number, indent: number) {
  const stmts: Stmt[] = [];
  let i = start;
  while (i < lines.length && lines[i].indent >= indent) {
    const { n, text } = lines[i];
    if (lines[i].indent > indent) {
      throw new CodeErrorThrow(
        n,
        'This line is pushed in (indented) but it isn’t inside a loop. Tap ⇤ to move it back.'
      );
    }
    const lower = text.toLowerCase();
    let m: RegExpMatchArray | null;
    if ((m = lower.match(/^step(?: (-?\d+))?$/))) {
      const count = m[1] === undefined ? 1 : Number(m[1]);
      if (count < 1 || count > MAX_STEPS) {
        throw new CodeErrorThrow(
          n,
          `Use a number from 1 to ${MAX_STEPS} after step.`
        );
      }
      stmts.push({ kind: 'step', count, line: n });
      i++;
    } else if ((m = lower.match(/^turn (left|right)$/))) {
      stmts.push({ kind: 'turn', side: m[1] as 'left' | 'right', line: n });
      i++;
    } else if (/^turn\b/.test(lower)) {
      throw new CodeErrorThrow(
        n,
        'Turn which way? Write “turn left” or “turn right”.'
      );
    } else if ((m = lower.match(/^(-?\d+) ?\. ?times(?: ?(->))?$/))) {
      const count = Number(m[1]);
      if (!m[2]) {
        throw new CodeErrorThrow(
          n,
          `A loop needs an arrow at the end: “${count}.times ->”.`
        );
      }
      if (count < 1 || count > MAX_TIMES) {
        throw new CodeErrorThrow(
          n,
          `Use a number from 1 to ${MAX_TIMES} before .times.`
        );
      }
      const next = lines[i + 1];
      if (!next || next.indent <= indent) {
        throw new CodeErrorThrow(
          n,
          'What should the loop repeat? Put the lines under it and push them in with ⇥.'
        );
      }
      const inner = parseBlock(lines, i + 1, next.indent);
      stmts.push({ kind: 'times', count, body: inner.stmts, line: n });
      i = inner.next;
    } else if (/^times\b|^\.times/.test(lower)) {
      throw new CodeErrorThrow(n, 'Put the number first, like “3.times ->”.');
    } else {
      throw unknownCommand(text, n);
    }
  }
  return { stmts, next: i };
}

function flatten(stmts: Stmt[], out: Action[]) {
  for (const s of stmts) {
    if (s.kind === 'step') {
      for (let k = 0; k < s.count; k++)
        out.push({ kind: 'step', line: s.line });
    } else if (s.kind === 'turn') {
      out.push({ kind: 'turn', side: s.side, line: s.line });
    } else {
      for (let k = 0; k < s.count; k++) flatten(s.body, out);
    }
    if (out.length > MAX_ACTIONS) {
      throw new CodeErrorThrow(
        s.line,
        'That’s a LOT of moves! Try smaller numbers.'
      );
    }
  }
}

export function compile(code: string): CompileResult {
  const lines = codeLines(code);
  if (!lines.length) {
    return {
      ok: false,
      error: {
        line: 1,
        message: 'Write some code first — tap a command below!',
      },
    };
  }
  try {
    const first = lines[0].indent;
    const { stmts, next } = parseBlock(lines, 0, first);
    if (next < lines.length) {
      throw new CodeErrorThrow(
        lines[next].n,
        'This line is further out than the first line. Tap ⇥ to line it up.'
      );
    }
    const actions: Action[] = [];
    flatten(stmts, actions);
    return { ok: true, actions, lineCount: lines.length };
  } catch (e) {
    if (e instanceof CodeErrorThrow) {
      return { ok: false, error: { line: e.line, message: e.message } };
    }
    throw e;
  }
}

const DELTA: Record<Dir, Pos> = {
  N: { x: 0, y: -1 },
  E: { x: 1, y: 0 },
  S: { x: 0, y: 1 },
  W: { x: -1, y: 0 },
};
const ORDER: Dir[] = ['N', 'E', 'S', 'W'];

export function turned(dir: Dir, side: 'left' | 'right'): Dir {
  return ORDER[(ORDER.indexOf(dir) + (side === 'right' ? 1 : 3)) % 4];
}

/** Monkey state after an action, for the animation. */
export interface Frame {
  x: number;
  y: number;
  dir: Dir;
  /** Total number of quarter turns so far (keeps the rotation smooth). */
  spin: number;
  /** Bananas eaten so far, as "x,y" keys. */
  eaten: string[];
  line: number;
  /** The monkey tried to move but couldn't (shown as a bump). */
  bump?: 'rock' | 'edge';
}

export interface SimResult {
  frames: Frame[];
  /** Every banana eaten and the monkey never bumped. */
  solved: boolean;
  bump?: { kind: 'rock' | 'edge'; line: number };
  bananasLeft: number;
}

export const posKey = (p: Pos) => `${p.x},${p.y}`;

export function simulate(map: LevelMap, actions: Action[]): SimResult {
  const rocks = new Set(map.rocks.map(posKey));
  const bananas = new Set(map.bananas.map(posKey));
  const eaten: string[] = [];
  let { x, y, dir } = map.start;
  let spin = 0;
  const frames: Frame[] = [];
  for (const a of actions) {
    if (a.kind === 'turn') {
      dir = turned(dir, a.side);
      spin += a.side === 'right' ? 1 : -1;
      frames.push({ x, y, dir, spin, eaten: [...eaten], line: a.line });
      continue;
    }
    const nx = x + DELTA[dir].x;
    const ny = y + DELTA[dir].y;
    const bump =
      nx < 0 || ny < 0 || nx >= map.cols || ny >= map.rows
        ? 'edge'
        : rocks.has(`${nx},${ny}`)
          ? 'rock'
          : undefined;
    if (bump) {
      frames.push({ x, y, dir, spin, eaten: [...eaten], line: a.line, bump });
      return {
        frames,
        solved: false,
        bump: { kind: bump, line: a.line },
        bananasLeft: bananas.size - eaten.length,
      };
    }
    x = nx;
    y = ny;
    const k = `${x},${y}`;
    if (bananas.has(k) && !eaten.includes(k)) eaten.push(k);
    frames.push({ x, y, dir, spin, eaten: [...eaten], line: a.line });
  }
  const bananasLeft = bananas.size - eaten.length;
  return { frames, solved: bananasLeft === 0, bananasLeft };
}

/** 3 stars at or under the level's line target, 2 just over, else 1. */
export function starsFor(lines: number, target: number): 1 | 2 | 3 {
  if (lines <= target) return 3;
  if (lines <= target + 2) return 2;
  return 1;
}

// ── Editing helpers for the tap-to-code buttons ──
// Each takes the code and caret position and returns the new code and where
// the caret should go, so a child can build a program without a keyboard.

export interface Edit {
  code: string;
  caret: number;
}

function lineAt(code: string, caret: number) {
  const start = code.lastIndexOf('\n', caret - 1) + 1;
  const nl = code.indexOf('\n', caret);
  const end = nl === -1 ? code.length : nl;
  return { start, end, text: code.slice(start, end) };
}

const indentOf = (text: string) => text.length - text.trimStart().length;

/** The 1-based line number the caret is on. */
export function caretLine(code: string, caret: number): number {
  return code.slice(0, caret).split('\n').length;
}

/**
 * Add a command on its own line below the caret's line (or on it, if that
 * line is empty). After a loop line the new line is pushed in; a new loop
 * also gets an empty pushed-in line ready for what it should repeat.
 */
export function insertCommand(
  code: string,
  caret: number,
  command: string
): Edit {
  const line = lineAt(code, caret);
  const isLoop = command.endsWith('->');
  let indent = indentOf(line.text);
  let at: number;
  let before: string;
  let after: string;
  if (line.text.trim() === '') {
    at = line.start;
    before = code.slice(0, line.start);
    after = code.slice(line.end);
  } else {
    if (line.text.trimEnd().endsWith('->')) indent += 2;
    at = line.end + 1;
    before = code.slice(0, line.end) + '\n';
    after = code.slice(line.end);
  }
  let text = ' '.repeat(indent) + command;
  if (isLoop) text += '\n' + ' '.repeat(indent + 2);
  return { code: before + text + after, caret: at + text.length };
}

/** Push the caret's line in (+1) or out (−1) by one level. */
export function indentLine(code: string, caret: number, delta: 1 | -1): Edit {
  const line = lineAt(code, caret);
  const indent = indentOf(line.text);
  const next = Math.max(0, indent + delta * 2);
  const text = ' '.repeat(next) + line.text.trimStart();
  return {
    code: code.slice(0, line.start) + text + code.slice(line.end),
    caret: Math.max(line.start, caret + (next - indent)),
  };
}

/** Remove the caret's line; the caret moves to the end of the line above. */
export function deleteLine(code: string, caret: number): Edit {
  const line = lineAt(code, caret);
  if (line.start === 0) {
    const rest = code.slice(Math.min(code.length, line.end + 1));
    return { code: rest, caret: 0 };
  }
  return {
    code: code.slice(0, line.start - 1) + code.slice(line.end),
    caret: line.start - 1,
  };
}

/** Change the number on a `step` or `N.times ->` line; null if the line has none. */
export function setLineNumber(
  code: string,
  caret: number,
  n: number
): Edit | null {
  const line = lineAt(code, caret);
  let text: string | null = null;
  const step = line.text.match(/^(\s*)step(?:\s+\d+)?\s*$/i);
  const times = line.text.match(/^(\s*)\d*(\s*\.\s*times.*)$/i);
  if (step) text = `${step[1]}step ${n}`;
  else if (times) text = `${times[1]}${n}${times[2]}`;
  if (text === null) return null;
  return {
    code: code.slice(0, line.start) + text + code.slice(line.end),
    caret: line.start + text.length,
  };
}
