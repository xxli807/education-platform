// The Code Monkey language: a tiny CodeMonkey-style language for kids.
//
//   step 3              move forward 3 squares (just `step` means 1)
//   turn left           turn on the spot
//   turn right
//   4.times ->          repeat the lines pushed in (indented) under it
//     step 2
//   hop = ->            teach the monkey a trick (a function) …
//     turn left
//   hop()               … and use it
//   x = 3               put a number in a box (a variable)
//   step x              use it; x = x + 1 changes it
//   until blocked ->    repeat until a rock or the edge is in front
//   if blocked ->       only when a rock or the edge is in front …
//   else ->             … otherwise this
//   # a comment         ignored
//
// `compile` checks the code and turns it into a program; `simulate` runs the
// program on a level and records every frame for the board animation.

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

export interface CodeError {
  line: number;
  message: string;
}

type Expr =
  | { kind: 'num'; value: number }
  | { kind: 'var'; name: string }
  | { kind: 'op'; op: '+' | '-' | '*'; a: Expr; b: Expr };

/** A check the monkey can make: is a rock or the edge right in front? */
interface Cond {
  not: boolean;
}

type Stmt =
  | { kind: 'step'; count: Expr; line: number }
  | { kind: 'turn'; side: 'left' | 'right'; line: number }
  | { kind: 'times'; count: Expr; body: Stmt[]; line: number }
  | { kind: 'until'; cond: Cond; body: Stmt[]; line: number }
  | {
      kind: 'if';
      cond: Cond;
      body: Stmt[];
      orElse?: Stmt[];
      line: number;
    }
  | { kind: 'assign'; name: string; value: Expr; line: number }
  | { kind: 'def'; name: string; body: Stmt[]; line: number }
  | { kind: 'call'; name: string; line: number };

/** Checked code, ready for `simulate`. */
export type Program = Stmt[];

export type CompileResult =
  | { ok: true; program: Program; lineCount: number }
  | { ok: false; error: CodeError };

const MAX_STEPS = 30;
const MAX_TIMES = 99;
// Stops runaway code from freezing the page.
const MAX_ACTIONS = 1000;
const MAX_WORK = 20000;
const MAX_UNTIL = 200;
const MAX_DEPTH = 20;

const KEYWORDS = new Set([
  'step',
  'turn',
  'left',
  'right',
  'times',
  'until',
  'if',
  'else',
  'not',
  'blocked',
]);

const COMMANDS = [
  'step',
  'turn left',
  'turn right',
  'times',
  'until blocked',
  'if blocked',
  'else',
];

interface Line {
  n: number;
  indent: number;
  text: string;
}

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

/** Code without comments, for a level's "use this idea" check. */
export function codeWithoutComments(code: string): string {
  return codeLines(code)
    .map(l => l.text)
    .join('\n');
}

/** Names of the tricks (functions) taught in the code, in order. */
export function definedTricks(code: string): string[] {
  const names: string[] = [];
  for (const m of code.matchAll(/^\s*([a-z_][a-z0-9_]*)\s*=\s*->/gim)) {
    const name = m[1].toLowerCase();
    if (!KEYWORDS.has(name) && !names.includes(name)) names.push(name);
  }
  return names;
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

function unknownCommand(
  text: string,
  line: number,
  tricks: string[]
): CodeErrorThrow {
  const lower = text.toLowerCase();
  if (tricks.includes(lower)) {
    return new CodeErrorThrow(
      line,
      `To use the trick, add brackets: “${lower}()”.`
    );
  }
  const options = [...COMMANDS, ...tricks.map(t => `${t}()`)];
  const word = lower.split(' ').slice(0, 2).join(' ');
  const guess = options
    .map(c => ({ c, d: editDistance(word.slice(0, c.length + 1), c) }))
    .sort((a, b) => a.d - b.d)[0];
  const hint =
    guess.d <= 2
      ? ` Did you mean “${guess.c === 'times' ? '3.times ->' : guess.c}”?`
      : '';
  return new CodeErrorThrow(line, `The monkey doesn't know “${text}”.${hint}`);
}

const NAME = '[a-z_][a-z0-9_]*';
const TERM = `(?:\\d+|${NAME})`;

function parseTerm(t: string, line: number): Expr {
  if (/^\d+$/.test(t)) return { kind: 'num', value: Number(t) };
  if (KEYWORDS.has(t)) {
    throw new CodeErrorThrow(
      line,
      `“${t}” is a command word, so it can’t be a box name. Try x or n.`
    );
  }
  return { kind: 'var', name: t };
}

function parseExpr(text: string, line: number): Expr {
  const m = text.match(new RegExp(`^(${TERM})(?: ?([+*-]) ?(${TERM}))?$`));
  if (!m) {
    throw new CodeErrorThrow(
      line,
      `The monkey can’t work out “${text}”. Use a number, a box like x, or something like x + 1.`
    );
  }
  const a = parseTerm(m[1], line);
  if (!m[2]) return a;
  return {
    kind: 'op',
    op: m[2] as '+' | '-' | '*',
    a,
    b: parseTerm(m[3], line),
  };
}

function parseCond(rest: string, word: string, line: number): Cond {
  const m = rest.match(/^(not )?blocked$/);
  if (!m) {
    throw new CodeErrorThrow(
      line,
      `The monkey can only check “blocked” (a rock or the edge right in front). Try “${word} blocked ->”.`
    );
  }
  return { not: !!m[1] };
}

function parseBlock(
  lines: Line[],
  start: number,
  indent: number,
  tricks: string[]
): { stmts: Stmt[]; next: number } {
  const stmts: Stmt[] = [];
  let i = start;

  // The pushed-in lines under a `->` header line.
  const body = (header: Line, what: string) => {
    const next = lines[i + 1];
    if (!next || next.indent <= header.indent) {
      throw new CodeErrorThrow(
        header.n,
        `What should ${what}? Put the lines under it and push them in with ⇥.`
      );
    }
    const inner = parseBlock(lines, i + 1, next.indent, tricks);
    i = inner.next;
    return inner.stmts;
  };
  const needArrow = (arrow: string | undefined, example: string, n: number) => {
    if (!arrow) {
      throw new CodeErrorThrow(n, `Add an arrow at the end: “${example}”.`);
    }
  };

  while (i < lines.length && lines[i].indent >= indent) {
    const ln = lines[i];
    const { n, text } = ln;
    if (ln.indent > indent) {
      throw new CodeErrorThrow(
        n,
        'This line is pushed in (indented) but it isn’t inside a loop or trick. Tap ⇤ to move it back.'
      );
    }
    const lower = text.toLowerCase();
    let m: RegExpMatchArray | null;
    const named = lower.match(new RegExp(`^(${NAME}) ?=`));
    if (named && KEYWORDS.has(named[1])) {
      throw new CodeErrorThrow(
        n,
        `“${named[1]}” is a command word, so it can’t be a name. Try another name, like x or hop.`
      );
    }
    if ((m = lower.match(/^step(?: (.+))?$/))) {
      const expr: Expr =
        m[1] === undefined ? { kind: 'num', value: 1 } : parseExpr(m[1], n);
      if (expr.kind === 'num' && (expr.value < 1 || expr.value > MAX_STEPS)) {
        throw new CodeErrorThrow(
          n,
          `Use a number from 1 to ${MAX_STEPS} after step.`
        );
      }
      stmts.push({ kind: 'step', count: expr, line: n });
      i++;
    } else if ((m = lower.match(/^turn (left|right)$/))) {
      stmts.push({ kind: 'turn', side: m[1] as 'left' | 'right', line: n });
      i++;
    } else if (/^turn\b/.test(lower)) {
      throw new CodeErrorThrow(
        n,
        'Turn which way? Write “turn left” or “turn right”.'
      );
    } else if (
      (m = lower.match(new RegExp(`^(-?${TERM}) ?\\. ?times(?: ?(->))?$`)))
    ) {
      const count = parseTerm(m[1].replace(/^-/, ''), n);
      if (m[1].startsWith('-') || (count.kind === 'num' && count.value < 1)) {
        throw new CodeErrorThrow(
          n,
          `Use a number from 1 to ${MAX_TIMES} before .times.`
        );
      }
      if (count.kind === 'num' && count.value > MAX_TIMES) {
        throw new CodeErrorThrow(
          n,
          `Use a number from 1 to ${MAX_TIMES} before .times.`
        );
      }
      needArrow(m[2], `${m[1]}.times ->`, n);
      stmts.push({
        kind: 'times',
        count,
        body: body(ln, 'the loop repeat'),
        line: n,
      });
    } else if (/^times\b|^\.times/.test(lower)) {
      throw new CodeErrorThrow(n, 'Put the number first, like “3.times ->”.');
    } else if ((m = lower.match(/^(until|if) (.+?)(?: ?(->))?$/))) {
      const word = m[1] as 'until' | 'if';
      const cond = parseCond(m[2], word, n);
      needArrow(m[3], `${word} ${m[2]} ->`, n);
      if (word === 'until') {
        stmts.push({
          kind: 'until',
          cond,
          body: body(ln, 'the loop repeat'),
          line: n,
        });
      } else {
        stmts.push({
          kind: 'if',
          cond,
          body: body(ln, 'happen when it’s true'),
          line: n,
        });
      }
    } else if (/^(until|if)$/.test(lower)) {
      throw new CodeErrorThrow(
        n,
        `What should the monkey check? Write “${lower} blocked ->”.`
      );
    } else if ((m = lower.match(/^else(?: ?(->))?$/))) {
      const prev = stmts[stmts.length - 1];
      if (!prev || prev.kind !== 'if' || prev.orElse) {
        throw new CodeErrorThrow(
          n,
          '“else” needs an “if” right above it, lined up with it.'
        );
      }
      needArrow(m[1], 'else ->', n);
      prev.orElse = body(ln, 'happen otherwise');
    } else if ((m = lower.match(new RegExp(`^(${NAME}) ?= ?(.+)$`)))) {
      const name = m[1];
      if (KEYWORDS.has(name)) {
        throw new CodeErrorThrow(
          n,
          `“${name}” is a command word, so it can’t be a name. Try another name.`
        );
      }
      if (/^-> ?\S/.test(m[2])) {
        throw new CodeErrorThrow(
          n,
          'Put the trick’s moves on the lines under it, pushed in with ⇥.'
        );
      }
      if (/^-?>?$/.test(m[2]) && m[2] !== '->') {
        throw new CodeErrorThrow(n, `To teach a trick write “${name} = ->”.`);
      }
      if (m[2] === '->') {
        stmts.push({
          kind: 'def',
          name,
          body: body(ln, `the trick ${name} do`),
          line: n,
        });
      } else {
        stmts.push({
          kind: 'assign',
          name,
          value: parseExpr(m[2], n),
          line: n,
        });
        i++;
      }
    } else if ((m = lower.match(new RegExp(`^(${NAME}) ?\\( ?\\)$`)))) {
      stmts.push({ kind: 'call', name: m[1], line: n });
      i++;
    } else {
      throw unknownCommand(text, n, tricks);
    }
  }
  return { stmts, next: i };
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
    const { stmts, next } = parseBlock(lines, 0, first, definedTricks(code));
    if (next < lines.length) {
      throw new CodeErrorThrow(
        lines[next].n,
        'This line is further out than the first line. Tap ⇥ to line it up.'
      );
    }
    return { ok: true, program: stmts, lineCount: lines.length };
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

/** Monkey state after a move, for the animation. */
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
  /** Every banana eaten, and the monkey never bumped or got stuck. */
  solved: boolean;
  bump?: { kind: 'rock' | 'edge'; line: number };
  /** The code went wrong while running (e.g. a box with no number yet). */
  error?: CodeError;
  bananasLeft: number;
}

export const posKey = (p: Pos) => `${p.x},${p.y}`;

class Bump {
  constructor(
    public kind: 'rock' | 'edge',
    public line: number
  ) {}
}

export function simulate(map: LevelMap, program: Program): SimResult {
  const rocks = new Set(map.rocks.map(posKey));
  const bananas = new Set(map.bananas.map(posKey));
  const eaten: string[] = [];
  let { x, y, dir } = map.start;
  let spin = 0;
  let moves = 0;
  let work = 0;
  const frames: Frame[] = [];
  const vars = new Map<string, number>();
  const tricks = new Map<string, Stmt[]>();

  const fail = (line: number, message: string) =>
    new CodeErrorThrow(line, message);

  const ahead = (): 'rock' | 'edge' | undefined => {
    const nx = x + DELTA[dir].x;
    const ny = y + DELTA[dir].y;
    if (nx < 0 || ny < 0 || nx >= map.cols || ny >= map.rows) return 'edge';
    return rocks.has(`${nx},${ny}`) ? 'rock' : undefined;
  };
  const check = (c: Cond) => (ahead() !== undefined) !== c.not;

  const value = (e: Expr, line: number): number => {
    if (e.kind === 'num') return e.value;
    if (e.kind === 'var') {
      const v = vars.get(e.name);
      if (v === undefined) {
        throw fail(
          line,
          `The box “${e.name}” doesn’t have a number yet. Put “${e.name} = 3” above this line.`
        );
      }
      return v;
    }
    const a = value(e.a, line);
    const b = value(e.b, line);
    return e.op === '+' ? a + b : e.op === '-' ? a - b : a * b;
  };

  const moved = (line: number) => {
    if (++moves > MAX_ACTIONS) {
      throw fail(line, 'That’s a LOT of moves! Try smaller numbers.');
    }
  };

  const run = (stmts: Stmt[], depth: number) => {
    for (const s of stmts) {
      if (++work > MAX_WORK) {
        throw fail(
          s.line,
          'Your code keeps going and going! Try smaller numbers.'
        );
      }
      switch (s.kind) {
        case 'step': {
          const n = value(s.count, s.line);
          if (n < 0 || n > MAX_STEPS) {
            throw fail(
              s.line,
              `That’s step ${n} — the monkey can step from 0 to ${MAX_STEPS} at a time.`
            );
          }
          for (let k = 0; k < n; k++) {
            moved(s.line);
            const bump = ahead();
            if (bump) {
              frames.push({
                x,
                y,
                dir,
                spin,
                eaten: [...eaten],
                line: s.line,
                bump,
              });
              throw new Bump(bump, s.line);
            }
            x += DELTA[dir].x;
            y += DELTA[dir].y;
            const key = `${x},${y}`;
            if (bananas.has(key) && !eaten.includes(key)) eaten.push(key);
            frames.push({ x, y, dir, spin, eaten: [...eaten], line: s.line });
          }
          break;
        }
        case 'turn':
          moved(s.line);
          dir = turned(dir, s.side);
          spin += s.side === 'right' ? 1 : -1;
          frames.push({ x, y, dir, spin, eaten: [...eaten], line: s.line });
          break;
        case 'times': {
          const n = value(s.count, s.line);
          if (n < 0 || n > MAX_TIMES) {
            throw fail(
              s.line,
              `That’s ${n}.times — use a number from 0 to ${MAX_TIMES}.`
            );
          }
          for (let k = 0; k < n; k++) run(s.body, depth);
          break;
        }
        case 'until': {
          let rounds = 0;
          while (!check(s.cond)) {
            if (++rounds > MAX_UNTIL) {
              throw fail(
                s.line,
                'This loop never stops! Make sure the monkey moves inside it.'
              );
            }
            run(s.body, depth);
          }
          break;
        }
        case 'if':
          if (check(s.cond)) run(s.body, depth);
          else if (s.orElse) run(s.orElse, depth);
          break;
        case 'assign':
          vars.set(s.name, value(s.value, s.line));
          break;
        case 'def':
          tricks.set(s.name, s.body);
          break;
        case 'call': {
          const body = tricks.get(s.name);
          if (!body) {
            throw fail(
              s.line,
              `Teach the monkey “${s.name}” first: write “${s.name} = ->” above, with its moves pushed in under it.`
            );
          }
          if (depth >= MAX_DEPTH) {
            throw fail(
              s.line,
              'Too many tricks inside tricks! Does a trick use itself?'
            );
          }
          run(body, depth + 1);
          break;
        }
      }
    }
  };

  const left = () => bananas.size - eaten.length;
  try {
    run(program, 0);
  } catch (e) {
    if (e instanceof Bump) {
      return {
        frames,
        solved: false,
        bump: { kind: e.kind, line: e.line },
        bananasLeft: left(),
      };
    }
    if (e instanceof CodeErrorThrow) {
      return {
        frames,
        solved: false,
        error: { line: e.line, message: e.message },
        bananasLeft: left(),
      };
    }
    throw e;
  }
  return { frames, solved: left() === 0, bananasLeft: left() };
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

/**
 * Change the number on a `step`, `N.times ->`, `x = N` or `x = x + N` line;
 * null if the line has no number to change.
 */
export function setLineNumber(
  code: string,
  caret: number,
  n: number
): Edit | null {
  const line = lineAt(code, caret);
  let text: string | null = null;
  const step = line.text.match(/^(\s*)step(?:\s+\d+)?\s*$/i);
  const times = line.text.match(/^(\s*)\d*(\s*\.\s*times.*)$/i);
  const assign = line.text.match(
    /^(\s*[a-z_][a-z0-9_]*\s*=\s*(?:[a-z_][a-z0-9_]*\s*[+*-]\s*)?)\d*\s*$/i
  );
  if (step) text = `${step[1]}step ${n}`;
  else if (times) text = `${times[1]}${n}${times[2]}`;
  else if (assign) text = `${assign[1]}${n}`;
  if (text === null) return null;
  return {
    code: code.slice(0, line.start) + text + code.slice(line.end),
    caret: line.start + text.length,
  };
}

/**
 * Add an `else ->` lined up with the `if` the caret's line belongs to,
 * straight after that if's pushed-in lines, with an empty pushed-in line
 * ready for what happens otherwise.
 */
export function insertElse(code: string, caret: number): Edit {
  const lines = code.split('\n');
  const row = caretLine(code, caret) - 1;
  // The if this else belongs to: the caret's line, or the nearest one above
  // that the caret's line sits inside.
  let ifRow = -1;
  let inside = indentOf(lines[row] ?? '');
  if ((lines[row] ?? '').trim() === '') inside = Infinity;
  for (let r = row; r >= 0; r--) {
    const t = lines[r];
    if (t.trim() === '') continue;
    if (/^\s*if\b/i.test(t) && (r === row || indentOf(t) < inside)) {
      ifRow = r;
      break;
    }
    inside = Math.min(inside, indentOf(t));
  }
  if (ifRow < 0) return insertCommand(code, caret, 'else ->');
  const indent = indentOf(lines[ifRow]);
  let last = ifRow;
  for (let r = ifRow + 1; r < lines.length; r++) {
    if (lines[r].trim() === '') continue;
    if (indentOf(lines[r]) <= indent) break;
    last = r;
  }
  // A blank line the caret was on (just below the body) is replaced.
  if ((lines[row] ?? '').trim() === '' && row > last) lines.splice(row, 1);
  const text = ' '.repeat(indent) + 'else ->\n' + ' '.repeat(indent + 2);
  const next = [
    ...lines.slice(0, last + 1),
    ...text.split('\n'),
    ...lines.slice(last + 1),
  ];
  // drop empty lines left over inside the if's body
  const cleaned = next.filter(
    (t, i) => !(t.trim() === '' && i > ifRow && i <= last)
  );
  const newCode = cleaned.join('\n');
  const elseRow = cleaned.findIndex(
    (t, i) => i > ifRow && /^\s*else ->$/.test(t)
  );
  const caretAt = cleaned.slice(0, elseRow + 2).join('\n').length;
  return { code: newCode, caret: caretAt };
}

/**
 * Like `setLineNumber`, but when the caret is on an empty line (e.g. just
 * after tapping a loop), change the line above it instead. The caret stays
 * where it was, so the next command still goes on the empty line.
 */
export function setNumberNear(
  code: string,
  caret: number,
  n: number
): Edit | null {
  const direct = setLineNumber(code, caret, n);
  if (direct) return direct;
  const line = lineAt(code, caret);
  if (line.text.trim() !== '' || line.start === 0) return null;
  const above = setLineNumber(code, line.start - 1, n);
  if (!above) return null;
  return { code: above.code, caret: caret + (above.code.length - code.length) };
}
