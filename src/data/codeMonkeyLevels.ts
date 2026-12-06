import type { Dir, LevelMap, Pos } from '../utils/codeMonkey';

// Code Monkey levels, in play order. Coordinates are (x, y) squares with
// (0, 0) at the top-left. `target` is the fewest lines of code needed for 3
// stars; `solution` is a reference answer used to check every level can be
// solved in `target` lines (it is never shown to the player).

export type Command =
  | 'step'
  | 'turnLeft'
  | 'turnRight'
  | 'times'
  | 'trick'
  | 'setVar'
  | 'stepVar'
  | 'addVar'
  | 'until'
  | 'ifBlocked'
  | 'ifNotBlocked'
  | 'else';

export interface World {
  id: number;
  title: string;
  emoji: string;
  /** What this world teaches, shown above its levels. */
  blurb: string;
  commands: Command[];
  /** Earned by finishing every level in the world (gold with all 3 stars). */
  badge: { emoji: string; name: string };
  /** The new idea, shown on the first level of the world (and on request). */
  lesson?: { text: string; code: string };
  /** Show 10 / 20 / 30 / 40 number buttons too (for long loops). */
  tens?: boolean;
}

export interface Level {
  id: string;
  world: number;
  title: string;
  /** What to do, shown above the board. **bold** and `code` are styled. */
  intro: string;
  /** Extra help, hidden until Lucas taps "Need a hint?". */
  hint: string;
  map: LevelMap;
  target: number;
  solution: string;
  /** Code already in the editor when the level opens. */
  starter?: string;
  /** The idea this level practises: no stars until the code uses it. */
  mustUse?: { pattern: string; message: string };
}

/**
 * A board drawn as text, one string per row: `.` grass, `#` rock, `B` banana,
 * and the monkey as `>` `<` `^` `v` facing that way.
 */
function grid(rows: string[]): LevelMap {
  const bananas: Pos[] = [];
  const rocks: Pos[] = [];
  let start: (Pos & { dir: Dir }) | null = null;
  const dirs: Record<string, Dir> = { '>': 'E', '<': 'W', '^': 'N', v: 'S' };
  rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch === '#') rocks.push({ x, y });
      else if (ch === 'B') bananas.push({ x, y });
      else if (dirs[ch]) start = { x, y, dir: dirs[ch] };
    })
  );
  if (!start) throw new Error('grid has no monkey');
  return { cols: rows[0].length, rows: rows.length, start, bananas, rocks };
}

const USES_TRICK = {
  pattern: '^\\s*[a-z_][a-z0-9_]*\\s*\\(\\s*\\)',
  message:
    'This level is about tricks — teach one with “name = ->” and use it!',
};
const USES_VARIABLE = {
  pattern: '^\\s*step [a-z_]',
  message:
    'This level is about boxes — put a number in a box like “x = 3”, then “step x”!',
};
const USES_UNTIL = {
  pattern: '^\\s*until\\b',
  message: 'This level is about “until” — let the monkey check for himself!',
};
const USES_IF = {
  pattern: '^\\s*if\\b',
  message: 'This level is about “if” — let the monkey decide for himself!',
};
const USES_ELSE = {
  pattern: '^\\s*else\\b',
  message: 'This level is about “else” — tell the monkey what to do otherwise!',
};

export const WORLDS: World[] = [
  {
    id: 1,
    badge: { emoji: '🥾', name: 'Explorer' },
    title: 'First Steps',
    emoji: '👣',
    blurb: 'Make the monkey walk with `step`.',
    commands: ['step'],
  },
  {
    id: 2,
    badge: { emoji: '🧭', name: 'Corner Turner' },
    title: 'Turning',
    emoji: '↪️',
    blurb: 'Turn corners with `turn left` and `turn right`.',
    commands: ['step', 'turnLeft', 'turnRight'],
  },
  {
    id: 3,
    badge: { emoji: '🔁', name: 'Loop Hero' },
    title: 'Loops',
    emoji: '🔁',
    blurb: 'Repeat code with `times` — less typing, more bananas!',
    commands: ['step', 'turnLeft', 'turnRight', 'times'],
  },
  {
    id: 4,
    badge: { emoji: '🏆', name: 'Loop Master' },
    title: 'Loop Master',
    emoji: '🏆',
    blurb: 'Loops, rocks and even a loop inside a loop.',
    commands: ['step', 'turnLeft', 'turnRight', 'times'],
  },
  {
    id: 5,
    badge: { emoji: '🧩', name: 'Trick Teacher' },
    title: 'Tricks',
    emoji: '🧩',
    blurb:
      'Teach the monkey a new trick (a **function**) and use it again and again.',
    commands: ['step', 'turnLeft', 'turnRight', 'times', 'trick'],
    lesson: {
      text: 'A **trick** is a name for some moves. Write the name, then `= ->`, and push its moves in under it. Use the trick by writing its name with brackets: `hop()`.',
      code: 'hop = ->      # teach the trick\n  turn left\n  step 1\n  turn right\n  step 1\nhop()         # do the trick\nhop()         # and again!',
    },
  },
  {
    id: 6,
    badge: { emoji: '📦', name: 'Box Boss' },
    title: 'Number Boxes',
    emoji: '📦',
    blurb: 'Keep a number in a box (a **variable**) and change it as you go.',
    commands: [
      'step',
      'turnLeft',
      'turnRight',
      'times',
      'setVar',
      'stepVar',
      'addVar',
    ],
    lesson: {
      text: 'A **box** (a variable) holds a number. `x = 3` puts 3 in the box called x, and `step x` steps 3. `x = x + 1` makes the number in the box one bigger — perfect for paths that grow!',
      code: 'x = 1\n4.times ->\n  step x       # 1, then 2, 3, 4\n  turn left\n  x = x + 1    # the box gets bigger',
    },
  },
  {
    id: 7,
    badge: { emoji: '🥷', name: 'Until Ninja' },
    title: 'Until',
    emoji: '🔄',
    blurb:
      'A loop that stops **by itself** when the monkey reaches a rock or the edge.',
    commands: ['step', 'turnLeft', 'turnRight', 'times', 'until'],
    lesson: {
      text: '`until blocked ->` repeats the lines under it **until** there is a rock or the edge right in front of the monkey. You don’t have to count the squares any more!',
      code: 'until blocked ->   # keep going…\n  step              # …until a rock is in front\nturn left',
    },
  },
  {
    id: 8,
    badge: { emoji: '🧠', name: 'Smart Thinker' },
    title: 'If / Else',
    emoji: '🤔',
    blurb: 'Let the monkey **decide** what to do — and find his own way!',
    commands: [
      'step',
      'turnLeft',
      'turnRight',
      'times',
      'until',
      'ifBlocked',
      'ifNotBlocked',
      'else',
      'trick',
    ],
    tens: true,
    lesson: {
      text: '`if blocked ->` runs the lines under it **only if** a rock or the edge is in front. `else ->` says what to do **otherwise**. Inside a loop, the monkey checks again every time round.',
      code: '30.times ->\n  if blocked ->\n    turn right   # wall? turn\n  else ->\n    step         # clear? walk',
    },
  },
];

export const LEVELS: Level[] = [
  // ── World 1: First Steps ──
  {
    id: '1-1',
    world: 1,
    title: 'Hello, Monkey!',
    intro:
      'The monkey is hungry! Tap **step**, change the number to how many squares he needs to walk, then press **Run**.',
    hint: 'Count the squares between the monkey and the banana. Try `step 3`.',
    map: {
      cols: 6,
      rows: 5,
      start: { x: 1, y: 2, dir: 'E' },
      bananas: [{ x: 4, y: 2 }],
      rocks: [],
    },
    target: 1,
    solution: 'step 3',
  },
  {
    id: '1-2',
    world: 1,
    title: 'Two Bananas',
    intro:
      'He grabs every banana he walks over. How far is it to the **last** one?',
    hint: 'Count the squares all the way to the far banana.',
    map: {
      cols: 7,
      rows: 5,
      start: { x: 0, y: 2, dir: 'E' },
      bananas: [
        { x: 2, y: 2 },
        { x: 5, y: 2 },
      ],
      rocks: [],
    },
    target: 1,
    solution: 'step 5',
  },
  {
    id: '1-3',
    world: 1,
    title: 'Going Down',
    intro:
      'The monkey always walks the way his **arrow** points. This time he is facing down.',
    hint: '`step` still means "walk forward" — forward is down now.',
    map: {
      cols: 5,
      rows: 5,
      start: { x: 2, y: 0, dir: 'S' },
      bananas: [
        { x: 2, y: 2 },
        { x: 2, y: 4 },
      ],
      rocks: [],
    },
    target: 1,
    solution: 'step 4',
  },
  {
    id: '1-4',
    world: 1,
    title: 'Stop in Time!',
    intro:
      'Careful — a **rock**! If the monkey walks into it he bumps his head. Stop right on the banana.',
    hint: 'Walk exactly to the banana and no further.',
    map: {
      cols: 7,
      rows: 5,
      start: { x: 0, y: 2, dir: 'E' },
      bananas: [{ x: 4, y: 2 }],
      rocks: [{ x: 5, y: 2 }],
    },
    target: 1,
    solution: 'step 4',
  },
  {
    id: '1-5',
    world: 1,
    title: 'Up the Tree',
    intro: 'Up we go! Get all three bananas.',
    hint: 'The top banana is 5 squares above the monkey.',
    map: {
      cols: 7,
      rows: 6,
      start: { x: 3, y: 5, dir: 'N' },
      bananas: [
        { x: 3, y: 4 },
        { x: 3, y: 2 },
        { x: 3, y: 0 },
      ],
      rocks: [],
    },
    target: 1,
    solution: 'step 5',
  },

  // ── World 2: Turning ──
  {
    id: '2-1',
    world: 2,
    title: 'Turn the Corner',
    intro:
      '**turn left** and **turn right** don’t move the monkey — they change which way he faces. Walk, turn, walk!',
    hint: '`step 3`, then `turn left`, then `step 3`.',
    map: {
      cols: 6,
      rows: 5,
      start: { x: 1, y: 4, dir: 'E' },
      bananas: [
        { x: 4, y: 4 },
        { x: 4, y: 1 },
      ],
      rocks: [],
    },
    target: 3,
    solution: 'step 3\nturn left\nstep 3',
  },
  {
    id: '2-2',
    world: 2,
    title: 'Right Turn',
    intro:
      'Which way is **right** for the monkey? Imagine you are him, facing the way his arrow points.',
    hint: 'Go up 2 squares, then turn right and walk 3.',
    map: {
      cols: 6,
      rows: 5,
      start: { x: 0, y: 3, dir: 'N' },
      bananas: [
        { x: 0, y: 1 },
        { x: 3, y: 1 },
      ],
      rocks: [],
    },
    target: 3,
    solution: 'step 2\nturn right\nstep 3',
  },
  {
    id: '2-3',
    world: 2,
    title: 'Zig and Zag',
    intro: 'Up and over, up and over. Get all four bananas.',
    hint: 'Steps of 2, turning left then right then left.',
    map: {
      cols: 7,
      rows: 5,
      start: { x: 0, y: 4, dir: 'E' },
      bananas: [
        { x: 2, y: 4 },
        { x: 2, y: 2 },
        { x: 4, y: 2 },
        { x: 4, y: 0 },
      ],
      rocks: [],
    },
    target: 7,
    solution:
      'step 2\nturn left\nstep 2\nturn right\nstep 2\nturn left\nstep 2',
  },
  {
    id: '2-4',
    world: 2,
    title: 'Around the Rock',
    intro: 'A rock is in the way! Walk **around** it to reach the banana.',
    hint: 'Turn left, step 1, turn right, walk past the rock, then turn right and step down.',
    map: {
      cols: 6,
      rows: 5,
      start: { x: 0, y: 2, dir: 'E' },
      bananas: [{ x: 4, y: 2 }],
      rocks: [{ x: 2, y: 2 }],
    },
    target: 6,
    solution: 'turn left\nstep 1\nturn right\nstep 4\nturn right\nstep 1',
  },
  {
    id: '2-5',
    world: 2,
    title: 'Banana Box',
    intro: 'Three bananas on three corners. Can you get them all?',
    hint: 'Walk 3, turn left, walk 3, turn left, walk 3.',
    map: {
      cols: 6,
      rows: 6,
      start: { x: 1, y: 4, dir: 'E' },
      bananas: [
        { x: 4, y: 4 },
        { x: 4, y: 1 },
        { x: 1, y: 1 },
      ],
      rocks: [],
    },
    target: 5,
    solution: 'step 3\nturn left\nstep 3\nturn left\nstep 3',
  },

  // ── World 3: Loops ──
  {
    id: '3-1',
    world: 3,
    title: 'Loop the Square',
    intro:
      'A **loop** repeats code for you! Every line pushed in under `4.times ->` happens 4 times. Use **⇥** to push a line in.',
    hint: 'Inside the loop: `step 3` and `turn left`.',
    map: {
      cols: 6,
      rows: 6,
      start: { x: 1, y: 4, dir: 'E' },
      bananas: [
        { x: 4, y: 4 },
        { x: 4, y: 1 },
        { x: 1, y: 1 },
        { x: 1, y: 3 },
      ],
      rocks: [],
    },
    target: 3,
    solution: '4.times ->\n  step 3\n  turn left',
    starter: '4.times ->\n  step 1',
  },
  {
    id: '3-2',
    world: 3,
    title: 'Staircase',
    intro: 'Climb the stairs! Each stair is the same, so use a loop.',
    hint: 'One stair is: step 1, turn left, step 1, turn right. How many stairs?',
    map: {
      cols: 7,
      rows: 6,
      start: { x: 0, y: 5, dir: 'E' },
      bananas: [
        { x: 1, y: 4 },
        { x: 2, y: 3 },
        { x: 3, y: 2 },
      ],
      rocks: [],
    },
    target: 5,
    solution: '3.times ->\n  step 1\n  turn left\n  step 1\n  turn right',
  },
  {
    id: '3-3',
    world: 3,
    title: 'Down the Hill',
    intro: 'Now the stairs go **down**. Count the stairs first!',
    hint: 'One stair: step 1, turn right, step 1, turn left — 4 times.',
    map: {
      cols: 7,
      rows: 6,
      start: { x: 0, y: 0, dir: 'E' },
      bananas: [
        { x: 1, y: 1 },
        { x: 2, y: 2 },
        { x: 3, y: 3 },
        { x: 4, y: 4 },
      ],
      rocks: [],
    },
    target: 5,
    solution: '4.times ->\n  step 1\n  turn right\n  step 1\n  turn left',
  },
  {
    id: '3-4',
    world: 3,
    title: 'Big Square',
    intro: 'A bigger square — and this time the monkey turns **right**.',
    hint: 'Each side is 4 squares long.',
    map: {
      cols: 7,
      rows: 7,
      start: { x: 1, y: 5, dir: 'N' },
      bananas: [
        { x: 1, y: 1 },
        { x: 5, y: 1 },
        { x: 5, y: 5 },
        { x: 3, y: 5 },
      ],
      rocks: [],
    },
    target: 3,
    solution: '4.times ->\n  step 4\n  turn right',
  },
  {
    id: '3-5',
    world: 3,
    title: 'Long and Short',
    intro: 'A rectangle has two long sides and two short sides. What repeats?',
    hint: 'Long side, turn, short side, turn — that happens 2 times.',
    map: {
      cols: 8,
      rows: 5,
      start: { x: 1, y: 3, dir: 'E' },
      bananas: [
        { x: 6, y: 3 },
        { x: 6, y: 1 },
        { x: 1, y: 1 },
        { x: 1, y: 2 },
      ],
      rocks: [],
    },
    target: 5,
    solution: '2.times ->\n  step 5\n  turn left\n  step 2\n  turn left',
  },

  // ── World 4: Loop Master ──
  {
    id: '4-1',
    world: 4,
    title: 'Rocky Stairs',
    intro: 'Longer stairs with rocks in the way. Watch out!',
    hint: 'Each stair: step 2, turn left, step 1, turn right.',
    map: {
      cols: 8,
      rows: 6,
      start: { x: 0, y: 5, dir: 'E' },
      bananas: [
        { x: 2, y: 4 },
        { x: 4, y: 3 },
        { x: 6, y: 2 },
      ],
      rocks: [
        { x: 3, y: 5 },
        { x: 5, y: 4 },
        { x: 7, y: 3 },
      ],
    },
    target: 5,
    solution: '3.times ->\n  step 2\n  turn left\n  step 1\n  turn right',
  },
  {
    id: '4-2',
    world: 4,
    title: 'Rock Garden',
    intro: 'Down through the rock garden. Find the pattern!',
    hint: 'Each part: step 1, turn right, step 2, turn left.',
    map: {
      cols: 7,
      rows: 7,
      start: { x: 0, y: 0, dir: 'E' },
      bananas: [
        { x: 1, y: 2 },
        { x: 2, y: 4 },
        { x: 3, y: 6 },
      ],
      rocks: [
        { x: 2, y: 0 },
        { x: 3, y: 2 },
        { x: 4, y: 4 },
      ],
    },
    target: 5,
    solution: '3.times ->\n  step 1\n  turn right\n  step 2\n  turn left',
  },
  {
    id: '4-3',
    world: 4,
    title: 'Rock Pile',
    intro: 'Walk all the way around the rock pile.',
    hint: 'It’s a rectangle: long side 5, short side 3.',
    map: {
      cols: 8,
      rows: 6,
      start: { x: 1, y: 4, dir: 'E' },
      bananas: [
        { x: 6, y: 4 },
        { x: 6, y: 1 },
        { x: 1, y: 1 },
        { x: 1, y: 3 },
      ],
      rocks: [
        { x: 2, y: 2 },
        { x: 3, y: 2 },
        { x: 4, y: 2 },
        { x: 5, y: 2 },
        { x: 2, y: 3 },
        { x: 3, y: 3 },
        { x: 4, y: 3 },
        { x: 5, y: 3 },
      ],
    },
    target: 5,
    solution: '2.times ->\n  step 5\n  turn left\n  step 3\n  turn left',
  },
  {
    id: '4-4',
    world: 4,
    title: 'Big Climb',
    intro: 'A tall staircase with a rock under every stair. Go **up** first!',
    hint: 'Each stair: turn left, step 1, turn right, step 1.',
    map: {
      cols: 8,
      rows: 7,
      start: { x: 1, y: 6, dir: 'E' },
      bananas: [
        { x: 2, y: 5 },
        { x: 3, y: 4 },
        { x: 4, y: 3 },
        { x: 5, y: 2 },
        { x: 6, y: 1 },
      ],
      rocks: [
        { x: 2, y: 6 },
        { x: 3, y: 5 },
        { x: 4, y: 4 },
        { x: 5, y: 3 },
        { x: 6, y: 2 },
      ],
    },
    target: 5,
    solution: '5.times ->\n  turn left\n  step 1\n  turn right\n  step 1',
  },
  {
    id: '4-5',
    world: 4,
    title: 'Loop in a Loop',
    intro:
      'A loop can go **inside** a loop! Make one small square, walk to the next one, and repeat the whole thing.',
    hint: 'Inner loop: 4 times step 2, turn left. Then step 4. Do all of that 2 times.',
    map: {
      cols: 10,
      rows: 6,
      start: { x: 1, y: 4, dir: 'E' },
      bananas: [
        { x: 3, y: 4 },
        { x: 3, y: 2 },
        { x: 1, y: 2 },
        { x: 7, y: 4 },
        { x: 7, y: 2 },
        { x: 5, y: 2 },
        { x: 9, y: 4 },
      ],
      rocks: [],
    },
    target: 5,
    solution: '2.times ->\n  4.times ->\n    step 2\n    turn left\n  step 4',
    starter: '2.times ->\n  4.times ->\n    step 2',
  },

  // ── World 5: Tricks (functions) ──
  {
    id: '5-1',
    world: 5,
    title: 'The Hop Trick',
    intro:
      'We already taught the monkey a trick called **hop**. Use it to climb the stairs — tap **📣 hop()** to add it!',
    hint: 'Each `hop()` climbs one stair. How many stairs are there?',
    map: grid(['......', '......', '...B..', '..B...', '.B....', '>.....']),
    target: 8,
    solution:
      'hop = ->\n  turn left\n  step 1\n  turn right\n  step 1\nhop()\nhop()\nhop()',
    starter: 'hop = ->\n  turn left\n  step 1\n  turn right\n  step 1\n',
    mustUse: {
      pattern: '^\\s*hop\\s*\\(',
      message: 'Use the hop trick: write “hop()”.',
    },
  },
  {
    id: '5-2',
    world: 5,
    title: 'Square Trick',
    intro:
      'Teach your own trick called **square** that walks a little square. Then use it three times — with some walking in between.',
    hint: '`square = ->` with `4.times ->`, `step 2`, `turn left` pushed in under it. Then: `square()`, `step 3`, `square()`, `turn left`, `step 3`, `turn right`, `square()`.',
    map: grid([
      '...B.B.',
      '.......',
      '.....B.',
      'B.BBBB.',
      '.......',
      '>.B..B.',
    ]),
    target: 11,
    solution:
      'square = ->\n  4.times ->\n    step 2\n    turn left\nsquare()\nstep 3\nsquare()\nturn left\nstep 3\nturn right\nsquare()',
    mustUse: USES_TRICK,
  },
  {
    id: '5-3',
    world: 5,
    title: 'Turn Around',
    intro:
      'Teach a trick called **back** that turns the monkey all the way around. Fetch the bananas at the end of each path and come back.',
    hint: '`back = ->` with two `turn left`s. Then 4 times: `step 3`, `back()`, `step 3`, `turn left`.',
    map: grid([
      '###B###',
      '###.###',
      '###.###',
      'B..^..B',
      '###.###',
      '###.###',
      '###B###',
    ]),
    target: 8,
    solution:
      'back = ->\n  turn left\n  turn left\n4.times ->\n  step 3\n  back()\n  step 3\n  turn left',
    mustUse: {
      pattern: '^\\s*back\\s*\\(',
      message: 'Use your back trick: write “back()”.',
    },
  },
  {
    id: '5-4',
    world: 5,
    title: 'Up and Down',
    intro:
      'Two tricks! **up** climbs a stair and **down** goes down one. The mountain goes up, up, down, up, down, down.',
    hint: '`up = ->`: turn left, step 1, turn right, step 1. `down = ->`: turn right, step 1, turn left, step 1. Then use them in the right order.',
    map: grid(['.......', '..B.B..', '.B.B.B.', '>####.B']),
    target: 16,
    solution:
      'up = ->\n  turn left\n  step 1\n  turn right\n  step 1\ndown = ->\n  turn right\n  step 1\n  turn left\n  step 1\nup()\nup()\ndown()\nup()\ndown()\ndown()',
    mustUse: USES_TRICK,
  },
  {
    id: '5-5',
    world: 5,
    title: 'Trick in a Trick',
    intro:
      'A trick can use another trick! Teach **stairs** that does `hop()` three times, then climb two big staircases.',
    hint: '`stairs = ->` with `3.times ->` and `hop()` pushed in. Then `stairs()`, `step 2`, `stairs()`.',
    map: grid([
      '........B',
      '.......B.',
      '......B..',
      '...B.B...',
      '..B......',
      '.B.......',
      '>........',
    ]),
    target: 11,
    solution:
      'hop = ->\n  turn left\n  step 1\n  turn right\n  step 1\nstairs = ->\n  3.times ->\n    hop()\nstairs()\nstep 2\nstairs()',
    starter: 'hop = ->\n  turn left\n  step 1\n  turn right\n  step 1\n',
    mustUse: {
      pattern: '^\\s*stairs\\s*\\(',
      message: 'Teach a trick called stairs and use it: “stairs()”.',
    },
  },

  // ── World 6: Number Boxes (variables) ──
  {
    id: '6-1',
    world: 6,
    title: 'Number Box',
    intro:
      'Put the number **3** in a box called **x** with `x = 3`. Then `step x` walks 3 squares!',
    hint: '`x = 3`, then `3.times ->` with `step x` and `turn left` pushed in.',
    map: grid(['......', '.B..B.', '......', '......', '.>..B.', '......']),
    target: 4,
    solution: 'x = 3\n3.times ->\n  step x\n  turn left',
    mustUse: USES_VARIABLE,
  },
  {
    id: '6-2',
    world: 6,
    title: 'Growing Spiral',
    intro:
      'Each side is **one longer** than the last. Change the box with `x = x + 1` every time round the loop.',
    hint: '`x = 1`, then `4.times ->` with `step x`, `turn left`, `x = x + 1`.',
    map: grid(['......', '.B..B.', '......', '...>B.', '......', '.B....']),
    target: 5,
    solution: 'x = 1\n4.times ->\n  step x\n  turn left\n  x = x + 1',
    mustUse: USES_VARIABLE,
  },
  {
    id: '6-3',
    world: 6,
    title: 'Growing Stairs',
    intro: 'The stairs get **bigger** each time: 1, then 2, then 3.',
    hint: 'One stair: `step x`, `turn left`, `step x`, `turn right`, then `x = x + 1`. Start with `x = 1`.',
    map: grid([
      '......B',
      '.......',
      '.......',
      '...B..B',
      '.......',
      '.B.B...',
      '>B.....',
    ]),
    target: 7,
    solution:
      'x = 1\n3.times ->\n  step x\n  turn left\n  step x\n  turn right\n  x = x + 1',
    mustUse: USES_VARIABLE,
  },
  {
    id: '6-4',
    world: 6,
    title: 'Shrinking Spiral',
    intro: 'Now the sides get **shorter**: 6, 5, 4, 3, 2, 1. Use `x = x - 1`.',
    hint: 'Start with `x = 6`. In a `6.times` loop: `step x`, `turn right`, `x = x - 1`.',
    map: grid([
      '>.....B',
      '.......',
      '..B.B..',
      '....B..',
      '.......',
      '..B...B',
    ]),
    target: 5,
    solution: 'x = 6\n6.times ->\n  step x\n  turn right\n  x = x - 1',
    mustUse: USES_VARIABLE,
  },
  {
    id: '6-5',
    world: 6,
    title: 'Giant Spiral',
    intro:
      'The biggest spiral yet — 8 sides, each one longer than the last. Can you do it in 5 lines?',
    hint: 'Just like Growing Spiral, but 8 times and turning **right**.',
    map: grid([
      'B.......',
      '........',
      '..B....B',
      '........',
      '....>B..',
      '........',
      '..B..B..',
      '........',
      'B......B',
    ]),
    target: 5,
    solution: 'x = 1\n8.times ->\n  step x\n  turn right\n  x = x + 1',
    mustUse: USES_VARIABLE,
  },

  // ── World 7: Until ──
  {
    id: '7-1',
    world: 7,
    title: 'Walk to the Rock',
    intro:
      'Let the monkey walk **until** there’s a rock in front of him. No counting needed!',
    hint: '`until blocked ->` with `step` pushed in under it.',
    map: grid([
      '.........',
      '.........',
      '>..B..B.#',
      '.........',
      '.........',
    ]),
    target: 2,
    solution: 'until blocked ->\n  step',
    mustUse: USES_UNTIL,
  },
  {
    id: '7-2',
    world: 7,
    title: 'Round the Garden',
    intro:
      'The edge of the garden counts as **blocked** too. Walk all the way round!',
    hint: '`4.times ->` with `until blocked ->` (and `step` under it), then `turn left`.',
    map: grid(['B..B...B', '........', '........', '........', '>......B']),
    target: 4,
    solution: '4.times ->\n  until blocked ->\n    step\n  turn left',
    mustUse: USES_UNTIL,
  },
  {
    id: '7-3',
    world: 7,
    title: 'Rock Spiral',
    intro:
      'Follow the path round and round to the middle. Every side is a different length — **until** doesn’t care!',
    hint: 'Walk until blocked, then turn right. Do that 9 times.',
    map: grid([
      '>.......B',
      '########.',
      'B.....B#.',
      '.#####.#.',
      '.#B.B#.#.',
      '.#.###.#.',
      '.#B...B#.',
      '.#######.',
      'B.......B',
    ]),
    target: 4,
    solution: '9.times ->\n  until blocked ->\n    step\n  turn right',
    mustUse: USES_UNTIL,
  },
  {
    id: '7-4',
    world: 7,
    title: 'Rocky Steps',
    intro:
      'Walk along each step until you reach a rock, then go down to the next step.',
    hint: '4 times: walk until blocked, `turn right`, `step`, `turn left`.',
    map: grid([
      '>..B#.....',
      '...B.B#...',
      '.....BB#..',
      '......B.B#',
      '........B.',
    ]),
    target: 6,
    solution:
      '4.times ->\n  until blocked ->\n    step\n  turn right\n  step\n  turn left',
    mustUse: USES_UNTIL,
  },
  {
    id: '7-5',
    world: 7,
    title: 'Snake Garden',
    intro:
      'Snake up the garden, row by row. The rows are all different lengths — rocks mark where each one ends.',
    hint: 'Go right until blocked, up 1, left until blocked, up 1 — and repeat 3 times. Watch which way to turn!',
    map: grid([
      'B.......',
      'B...B...',
      '#B..B#..',
      '#B....B#',
      '..B...B#',
      '.#B.B...',
      '>...B...',
    ]),
    target: 11,
    solution:
      '3.times ->\n  until blocked ->\n    step\n  turn left\n  step\n  turn left\n  until blocked ->\n    step\n  turn right\n  step\n  turn right',
    mustUse: USES_UNTIL,
  },

  // ── World 8: If / Else ──
  {
    id: '8-1',
    world: 8,
    title: 'Safe Steps',
    intro:
      'Only step **if not blocked**. Then even a big loop is safe — the monkey won’t walk into the rock!',
    hint: '`10.times ->`, then `if not blocked ->` pushed in, and `step` pushed in again.',
    map: grid(['.........', '>..B..B#.', '.........']),
    target: 3,
    solution: '10.times ->\n  if not blocked ->\n    step',
    mustUse: USES_IF,
  },
  {
    id: '8-2',
    world: 8,
    title: 'Look and Turn',
    intro:
      'Every time round: **if** there’s a rock in front, turn left. Then step.',
    hint: '`8.times ->` with `if blocked ->` (and `turn left` under it), then `step` — lined up with the if.',
    map: grid(['....B.', '......', '......', '......', '>...B#']),
    target: 4,
    solution: '8.times ->\n  if blocked ->\n    turn left\n  step',
    mustUse: USES_IF,
  },
  {
    id: '8-3',
    world: 8,
    title: 'Wall or Walk?',
    intro:
      'If blocked, turn right — **else** step. Use a big loop: the monkey never bumps, so extra goes are fine!',
    hint: '`40.times ->`, `if blocked ->` with `turn right`, then `else ->` with `step`.',
    map: grid([
      '>.....B',
      '######.',
      'B...B#.',
      '.###.#.',
      '.#B.B#.',
      '.#####.',
      'B.....B',
    ]),
    target: 5,
    solution:
      '40.times ->\n  if blocked ->\n    turn right\n  else ->\n    step',
    mustUse: USES_ELSE,
  },
  {
    id: '8-4',
    world: 8,
    title: 'Left or Right?',
    intro:
      'This path turns **both** ways! If blocked, try left. If that’s blocked too, turn around to face right.',
    hint: 'Inside `if blocked ->`: `turn left`, then another `if blocked ->` with `turn right` twice. `else ->` step.',
    map: grid([
      '######BB',
      '######.#',
      '######.#',
      '###B..B#',
      '###.####',
      '>..B####',
    ]),
    target: 8,
    solution:
      '20.times ->\n  if blocked ->\n    turn left\n    if blocked ->\n      turn right\n      turn right\n  else ->\n    step',
    mustUse: USES_ELSE,
  },
  {
    id: '8-5',
    world: 8,
    title: 'Code Champion',
    intro:
      'Teach the monkey a **smart walk** trick that decides which way to go, then use it in a loop to get through the big maze.',
    hint: 'Put your Left-or-Right code inside `walk = ->`, then `30.times ->` with `walk()`.',
    map: grid([
      'BBB######',
      '##B....B#',
      '#######.#',
      '#######.#',
      '####B..B#',
      '####.####',
      '>...B####',
    ]),
    target: 10,
    solution:
      'walk = ->\n  if blocked ->\n    turn left\n    if blocked ->\n      turn right\n      turn right\n  else ->\n    step\n30.times ->\n  walk()',
    mustUse: USES_TRICK,
  },
];
