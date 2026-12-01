import type { LevelMap } from '../utils/codeMonkey';

// Code Monkey levels, in play order. Coordinates are (x, y) squares with
// (0, 0) at the top-left. `target` is the fewest lines of code needed for 3
// stars; `solution` is a reference answer used to check every level can be
// solved in `target` lines (it is never shown to the player).

export type Command = 'step' | 'turnLeft' | 'turnRight' | 'times';

export interface World {
  id: number;
  title: string;
  emoji: string;
  /** What this world teaches, shown above its levels. */
  blurb: string;
  commands: Command[];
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
}

export const WORLDS: World[] = [
  {
    id: 1,
    title: 'First Steps',
    emoji: '👣',
    blurb: 'Make the monkey walk with `step`.',
    commands: ['step'],
  },
  {
    id: 2,
    title: 'Turning',
    emoji: '↪️',
    blurb: 'Turn corners with `turn left` and `turn right`.',
    commands: ['step', 'turnLeft', 'turnRight'],
  },
  {
    id: 3,
    title: 'Loops',
    emoji: '🔁',
    blurb: 'Repeat code with `times` — less typing, more bananas!',
    commands: ['step', 'turnLeft', 'turnRight', 'times'],
  },
  {
    id: 4,
    title: 'Loop Master',
    emoji: '🏆',
    blurb: 'Loops, rocks and even a loop inside a loop.',
    commands: ['step', 'turnLeft', 'turnRight', 'times'],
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
];
