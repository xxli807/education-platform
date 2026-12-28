/**
 * Round generators for the Kindy and Year 1 steps of Play & Learn.
 *
 * Kindy  = getting ready for / first year of school: 3 choices (4 at Level 2), numbers to 10,
 *          every question read aloud, nothing needs reading to be answered.
 * Year 1 = the next step: 4 choices, reading short words, numbers to 20+.
 */
import type { OptionArt, Round, ShapeName } from './playTypes';

export type KindyGameId =
  | 'letterMatch'
  | 'giraffeLetters'
  | 'soundMatch'
  | 'rhymeTime'
  | 'syllables'
  | 'sightWords'
  | 'countTap'
  | 'tenFrame'
  | 'nextNumber'
  | 'moreLess'
  | 'shapes'
  | 'patterns'
  | 'sizes'
  | 'oddOneOut';

export type Year1GameId =
  | 'missingLetter'
  | 'middleSound'
  | 'readWord'
  | 'sightWords2'
  | 'countTap20'
  | 'addUp'
  | 'takeAway'
  | 'numberBonds'
  | 'numberOrder'
  | 'skipCount'
  | 'clockTime'
  | 'weekDays';

type Pic = [word: string, emoji: string];

const ALPHABET = 'abcdefghijklmnopqrstuvwxyz'.split('');

const COUNT_EMOJIS = [
  '🐥',
  '🍓',
  '⭐',
  '🎈',
  '🐠',
  '🌸',
  '🦋',
  '🍩',
  '🚗',
  '🐞',
];

/** clear first letters: no blends like "tree", where the T sounds like "ch" */
const FIRST_LETTER_WORDS: Pic[] = [
  ['apple', '🍎'],
  ['ball', '🏀'],
  ['banana', '🍌'],
  ['bee', '🐝'],
  ['bus', '🚌'],
  ['cat', '🐱'],
  ['cow', '🐮'],
  ['dog', '🐶'],
  ['duck', '🦆'],
  ['egg', '🥚'],
  ['fish', '🐟'],
  ['hat', '🎩'],
  ['key', '🔑'],
  ['lion', '🦁'],
  ['milk', '🥛'],
  ['moon', '🌙'],
  ['nose', '👃'],
  ['octopus', '🐙'],
  ['pig', '🐷'],
  ['robot', '🤖'],
  ['sun', '☀️'],
  ['sock', '🧦'],
  ['tiger', '🐯'],
  ['umbrella', '☂️'],
  ['zebra', '🦓'],
];

/** grouped by the SOUND they start with (cat and key share one) */
const SOUND_GROUPS: Pic[][] = [
  [
    ['ball', '🏀'],
    ['bee', '🐝'],
    ['bus', '🚌'],
    ['banana', '🍌'],
    ['bear', '🐻'],
  ],
  [
    ['cat', '🐱'],
    ['car', '🚗'],
    ['cow', '🐮'],
    ['key', '🔑'],
    ['cake', '🎂'],
  ],
  [
    ['dog', '🐶'],
    ['duck', '🦆'],
    ['dolphin', '🐬'],
    ['door', '🚪'],
  ],
  [
    ['fish', '🐟'],
    ['fox', '🦊'],
    ['foot', '🦶'],
    ['fire', '🔥'],
  ],
  [
    ['hat', '🎩'],
    ['house', '🏠'],
    ['horse', '🐴'],
    ['hand', '✋'],
  ],
  [
    ['lion', '🦁'],
    ['leaf', '🍃'],
    ['lemon', '🍋'],
    ['lollipop', '🍭'],
  ],
  [
    ['moon', '🌙'],
    ['milk', '🥛'],
    ['monkey', '🐵'],
    ['mouse', '🐭'],
  ],
  [
    ['pig', '🐷'],
    ['pizza', '🍕'],
    ['pear', '🍐'],
    ['penguin', '🐧'],
  ],
  [
    ['rabbit', '🐰'],
    ['robot', '🤖'],
    ['rainbow', '🌈'],
    ['rocket', '🚀'],
  ],
  [
    ['sun', '☀️'],
    ['sock', '🧦'],
    ['soap', '🧼'],
    ['sandwich', '🥪'],
  ],
  [
    ['tiger', '🐯'],
    ['tomato', '🍅'],
    ['tooth', '🦷'],
    ['turtle', '🐢'],
  ],
];

const RHYME_GROUPS: Pic[][] = [
  [
    ['cat', '🐱'],
    ['hat', '🎩'],
    ['bat', '🦇'],
  ],
  [
    ['dog', '🐶'],
    ['frog', '🐸'],
  ],
  [
    ['bee', '🐝'],
    ['tree', '🌳'],
    ['key', '🔑'],
  ],
  [
    ['cake', '🎂'],
    ['snake', '🐍'],
  ],
  [
    ['moon', '🌙'],
    ['spoon', '🥄'],
  ],
  [
    ['goat', '🐐'],
    ['boat', '⛵'],
    ['coat', '🧥'],
  ],
  [
    ['mouse', '🐭'],
    ['house', '🏠'],
  ],
  [
    ['star', '⭐'],
    ['car', '🚗'],
  ],
  [
    ['fox', '🦊'],
    ['box', '📦'],
  ],
  [
    ['bear', '🐻'],
    ['pear', '🍐'],
    ['chair', '🪑'],
  ],
  [
    ['snail', '🐌'],
    ['whale', '🐋'],
  ],
];

const SYLLABLE_WORDS: Pic[][] = [
  [
    ['cat', '🐱'],
    ['fish', '🐟'],
    ['sun', '☀️'],
    ['bus', '🚌'],
    ['duck', '🦆'],
    ['moon', '🌙'],
  ],
  [
    ['apple', '🍎'],
    ['monkey', '🐵'],
    ['rabbit', '🐰'],
    ['pencil', '✏️'],
    ['pizza', '🍕'],
    ['robot', '🤖'],
  ],
  [
    ['banana', '🍌'],
    ['butterfly', '🦋'],
    ['elephant', '🐘'],
    ['kangaroo', '🦘'],
    ['octopus', '🐙'],
    ['dinosaur', '🦕'],
  ],
];

const SIGHT_WORDS = [
  'I',
  'the',
  'is',
  'it',
  'in',
  'to',
  'me',
  'my',
  'go',
  'no',
  'we',
  'see',
  'can',
  'and',
  'up',
  'at',
];
const SIGHT_WORDS_2 = [
  'said',
  'was',
  'they',
  'have',
  'like',
  'come',
  'look',
  'play',
  'went',
  'what',
  'with',
  'you',
  'are',
  'she',
  'this',
  'that',
  'some',
  'little',
  'want',
  'from',
];

const CVC_WORDS: Pic[] = [
  ['cat', '🐱'],
  ['hat', '🎩'],
  ['bat', '🦇'],
  ['van', '🚐'],
  ['map', '🗺️'],
  ['bed', '🛏️'],
  ['hen', '🐔'],
  ['pen', '🖊️'],
  ['web', '🕸️'],
  ['pig', '🐷'],
  ['dog', '🐶'],
  ['fox', '🦊'],
  ['box', '📦'],
  ['log', '🪵'],
  ['sun', '☀️'],
  ['bus', '🚌'],
  ['bug', '🐛'],
  ['nut', '🥜'],
];

const SORT_GROUPS: { one: string; items: Pic[] }[] = [
  {
    one: 'an animal',
    items: [
      ['dog', '🐶'],
      ['cow', '🐮'],
      ['lion', '🦁'],
      ['frog', '🐸'],
      ['rabbit', '🐰'],
    ],
  },
  {
    one: 'a fruit',
    items: [
      ['apple', '🍎'],
      ['banana', '🍌'],
      ['grapes', '🍇'],
      ['strawberry', '🍓'],
      ['orange', '🍊'],
    ],
  },
  {
    one: 'something we ride in',
    items: [
      ['car', '🚗'],
      ['bus', '🚌'],
      ['train', '🚂'],
      ['boat', '⛵'],
      ['plane', '✈️'],
    ],
  },
  {
    one: 'something we wear',
    items: [
      ['shirt', '👕'],
      ['pants', '👖'],
      ['socks', '🧦'],
      ['shoe', '👟'],
      ['cap', '🧢'],
    ],
  },
];

const PATTERN_SETS = [
  ['🔴', '🔵', '🟡'],
  ['🐶', '🐱', '🐸'],
  ['🍎', '🍌', '🍇'],
  ['⭐', '🌙', '☀️'],
  ['🚗', '🚌', '🚲'],
];

const SHAPE_NAMES: ShapeName[] = [
  'circle',
  'square',
  'triangle',
  'rectangle',
  'oval',
  'star',
  'heart',
];

const DAYS = [
  'Monday',
  'Tuesday',
  'Wednesday',
  'Thursday',
  'Friday',
  'Saturday',
  'Sunday',
];

// ─── Helpers ──────────────────────────────────────────────────────────────────
const randInt = (min: number, max: number) =>
  Math.floor(Math.random() * (max - min + 1)) + min;
const pick = <T>(arr: readonly T[]): T => arr[randInt(0, arr.length - 1)];
function shuffle<T>(arr: readonly T[]): T[] {
  const out = [...arr];
  for (let i = out.length - 1; i > 0; i--) {
    const j = randInt(0, i);
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

const withOthers = (answer: string, pool: readonly string[], count: number) =>
  shuffle([
    answer,
    ...shuffle(pool.filter(p => p !== answer)).slice(0, count - 1),
  ]);

/** nearby wrong numbers, so the child has to count rather than guess */
function numbersNear(n: number, count: number, min: number, max: number) {
  const pool: string[] = [];
  for (let d = 1; pool.length < count + 1 && d < 20; d++) {
    if (n - d >= min) pool.push(String(n - d));
    if (n + d <= max) pool.push(String(n + d));
  }
  return shuffle([String(n), ...shuffle(pool).slice(0, count - 1)]);
}

const emojiArt = (pics: Pic[]): Record<string, OptionArt> =>
  Object.fromEntries(pics.map(([w, emoji]) => [w, { kind: 'emoji', emoji }]));

const list = (words: string[]) =>
  `${words.slice(0, -1).join(', ')}, or ${words[words.length - 1]}`;

/** rows of five make a big collection easy to count */
const inFives = (emoji: string, n: number) =>
  Array.from({ length: Math.ceil(n / 5) }, (_, i) =>
    emoji.repeat(Math.min(5, n - i * 5))
  ).join('\n');

const plural = (n: number, one: string) => `${n} ${one}${n === 1 ? '' : 's'}`;

/** one word per group: a target, a partner from its group, then others */
function partnerRound(groups: Pic[][], choices: number) {
  const [home, ...rest] = shuffle(groups);
  const [target, partner] = shuffle(home);
  const pics = shuffle([
    partner,
    ...rest.slice(0, choices - 1).map(g => pick(g)),
  ]);
  return { target, partner, pics, options: pics.map(p => p[0]) };
}

function sightWordRound(words: string[], count: number): Round {
  const word = pick(words);
  return {
    display: '👂',
    prompt: 'Listen, then tap the word you hear',
    options: withOthers(word, words, count),
    answer: word,
    bigOptions: true,
    say: `Find the word: ${word}. ${word}.`,
    hint: tapped => `That one says ${tapped}. Find ${word}.`,
    sayAfter: `That word is ${word}.`,
    spokenOnly: word,
  };
}

function countRound(n: number, options: string[]): Round {
  const emoji = pick(COUNT_EMOJIS);
  return {
    display: inFives(emoji, n),
    count: {
      emoji,
      rows: Array.from({ length: Math.ceil(n / 5) }, (_, i) =>
        Math.min(5, n - i * 5)
      ),
    },
    prompt: 'Touch and count, then hop to that number!',
    options,
    answer: String(n),
    say: 'Touch each one to count, then hop to that number!',
    sayAfter: `There ${n === 1 ? 'is' : 'are'} ${n}.`,
  };
}

// ─── Generators ───────────────────────────────────────────────────────────────
export const KINDY_ROUNDS: Record<
  KindyGameId | Year1GameId,
  (choices: number) => Round
> = {
  letterMatch: choices => {
    const letter = pick(ALPHABET);
    return {
      display: letter.toUpperCase(),
      prompt: `Hop to the little letter for "${letter.toUpperCase()}"`,
      options: withOthers(
        letter,
        // big I and little l look the same
        ALPHABET.filter(l => l !== (letter === 'i' ? 'l' : '')),
        choices
      ),
      answer: letter,
      say: `${letter.toUpperCase()}! Hop to the little ${letter.toUpperCase()}!`,
      sayAfter: `This is little ${letter.toUpperCase()}.`,
    };
  },

  giraffeLetters: choices => {
    const [word, emoji] = pick(FIRST_LETTER_WORDS);
    // cat and key: never offer c with k, they make the same sound
    const clash = word[0] === 'c' ? 'k' : word[0] === 'k' ? 'c' : '';
    return {
      display: `${emoji}\n${word}`,
      prompt: 'Which letter does it start with?',
      options: withOthers(
        word[0],
        ALPHABET.filter(l => l !== clash),
        choices
      ),
      answer: word[0],
      say: `${word}. What letter does ${word} start with?`,
      sayAfter: `${word} starts with ${word[0].toUpperCase()}.`,
    };
  },

  soundMatch: choices => {
    const { target, partner, pics, options } = partnerRound(
      SOUND_GROUPS,
      choices
    );
    return {
      display: target[1],
      prompt: `Which one starts with the same sound as ${target[0]}?`,
      options,
      answer: partner[0],
      art: emojiArt(pics),
      captions: 'after',
      say: `${target[0]}. Which one starts with the same sound as ${target[0]}? ${list(options)}?`,
      hint: tapped =>
        `${target[0]}, ${tapped}. Those start with different sounds.`,
      sayAfter: `${target[0]}, ${partner[0]}. They start with the same sound.`,
    };
  },

  rhymeTime: choices => {
    const { target, partner, pics, options } = partnerRound(
      RHYME_GROUPS,
      choices
    );
    return {
      display: target[1],
      prompt: `Which one rhymes with ${target[0]}?`,
      options,
      answer: partner[0],
      art: emojiArt(pics),
      captions: 'after',
      say: `${target[0]}. Which one rhymes with ${target[0]}? ${list(options)}?`,
      hint: tapped => `${target[0]}, ${tapped}. Those don't rhyme.`,
      sayAfter: `${target[0]}, ${partner[0]}. They rhyme!`,
    };
  },

  syllables: () => {
    const count = randInt(1, 3);
    const [word, emoji] = pick(SYLLABLE_WORDS[count - 1]);
    return {
      display: `${emoji}\n${word}`,
      prompt: 'Say it and clap it. How many claps?',
      options: ['1', '2', '3'],
      answer: String(count),
      art: {
        '1': { kind: 'emoji', emoji: '👏' },
        '2': { kind: 'emoji', emoji: '👏👏' },
        '3': { kind: 'emoji', emoji: '👏👏👏' },
      },
      captions: 'always',
      say: `${word}. Say it and clap it. How many claps in ${word}?`,
      hint: () => `Say ${word} slowly, and clap each part.`,
      sayAfter: `${word} has ${plural(count, 'clap')}.`,
    };
  },

  sightWords: choices => sightWordRound(SIGHT_WORDS, choices),

  countTap: choices => {
    const n = randInt(1, 10);
    return countRound(n, numbersNear(n, choices, 1, 10));
  },

  tenFrame: choices => {
    const n = randInt(1, 10);
    return {
      display: '',
      prompt: 'Touch and count. How many dots?',
      options: numbersNear(n, choices, 0, 10),
      answer: String(n),
      bigOptions: true,
      visual: { kind: 'tenFrame', n },
      say: 'Touch each dot to count. How many dots?',
      hint: () => 'Touch each dot and count again.',
      sayAfter:
        n > 5 && n < 10
          ? `${n}. That is 5 and ${n - 5} more.`
          : `There ${n === 1 ? 'is' : 'are'} ${n}.`,
    };
  },

  nextNumber: choices => {
    const down = Math.random() < 0.3;
    const start = down ? randInt(4, 10) : randInt(1, 7);
    const seq = [0, 1, 2].map(i => (down ? start - i : start + i));
    const next = down ? start - 3 : start + 3;
    return {
      display: `${seq.join(', ')}, ?`,
      prompt: down ? 'Counting back! What comes next?' : 'What comes next?',
      options: numbersNear(next, choices, 0, 11),
      answer: String(next),
      bigOptions: true,
      say: `${down ? 'Counting back. ' : ''}${seq.join(', ')}. What comes next?`,
      hint: () => `Say it with me: ${seq.join(', ')}, and then?`,
      sayAfter: `${seq.join(', ')}, ${next}.`,
    };
  },

  moreLess: () => {
    const a = randInt(1, 9);
    let b = randInt(1, 9);
    if (b === a) b = a === 9 ? 8 : a + 1;
    const more = Math.random() < 0.6;
    const emoji = pick(COUNT_EMOJIS);
    const answer = more ? Math.max(a, b) : Math.min(a, b);
    return {
      display: more ? '🔼' : '🔽',
      prompt: more ? 'Which box has MORE?' : 'Which box has FEWER?',
      options: [String(a), String(b)],
      answer: String(answer),
      art: Object.fromEntries(
        [a, b].map(n => [n, { kind: 'emoji', emoji: emoji.repeat(n) }])
      ),
      captions: 'after',
      say: more
        ? 'Which box has more?'
        : 'Which box has fewer? That means not as many.',
      hint: () =>
        more
          ? 'Look for the box with lots.'
          : 'Look for the box with only a few.',
      sayAfter: `${answer} is ${more ? 'more' : 'fewer'} than ${a + b - answer}.`,
    };
  },

  shapes: choices => {
    const name = pick(SHAPE_NAMES);
    // a square IS a rectangle and a circle is a round oval: never offer both
    const clash =
      name === 'rectangle' ? 'square' : name === 'oval' ? 'circle' : '';
    const options = withOthers(
      name,
      SHAPE_NAMES.filter(s => s !== clash),
      choices
    );
    const turns: Partial<Record<ShapeName, number[]>> = {
      triangle: [0, 25, 180],
      rectangle: [0, 90],
      oval: [0, 90],
    };
    const hue = randInt(0, 5);
    return {
      display: '🔎',
      prompt: `Find the ${name}`,
      options,
      answer: name,
      art: Object.fromEntries(
        options.map((s, i) => [
          s,
          {
            kind: 'shape',
            shape: s as ShapeName,
            turn: pick(turns[s as ShapeName] ?? [0]),
            hue: (hue + i) % 6,
          },
        ])
      ),
      captions: 'after',
      say: `Find the ${name}.`,
      hint: tapped =>
        `That is ${tapped === 'oval' ? 'an' : 'a'} ${tapped}. Find the ${name}.`,
      sayAfter: {
        circle: 'A circle is round all the way.',
        square: 'A square has 4 sides, all the same.',
        triangle: 'A triangle has 3 sides and 3 corners.',
        rectangle: 'A rectangle has 4 sides and 4 corners.',
        oval: 'An oval is round, like an egg.',
        star: 'That is a star.',
        heart: 'That is a heart.',
      }[name],
    };
  },

  patterns: () => {
    const [a, b, c] = shuffle(pick(PATTERN_SETS));
    const unit = pick([
      [a, b],
      [a, b],
      [a, b, c],
      [a, a, b],
      [a, b, b],
    ]);
    // always show the repeating part twice before asking
    const shown = unit.length * 2 + randInt(0, unit.length - 1);
    const seq = Array.from({ length: shown }, (_, i) => unit[i % unit.length]);
    const answer = unit[shown % unit.length];
    return {
      display: `${seq.join('')}❓`,
      prompt: 'What comes next in the pattern?',
      options: shuffle([a, b, c]),
      answer,
      bigOptions: true,
      displayRow: true,
      say: 'Look at the pattern. What comes next?',
      hint: () => 'Point to each picture and say it out loud.',
      sayAfter: 'The pattern goes over and over again.',
    };
  },

  sizes: () => {
    const strips = Math.random() < 0.5;
    const big = Math.random() < 0.5;
    const word = strips
      ? big
        ? 'longest'
        : 'shortest'
      : big
        ? 'biggest'
        : 'smallest';
    const emoji = pick(['🐘', '🍎', '🐶', '🎈', '🌳', '🐟']);
    const hue = randInt(0, 5);
    const art: Record<string, OptionArt> = strips
      ? {
          small: { kind: 'strip', width: 35, hue },
          middle: { kind: 'strip', width: 62, hue: (hue + 1) % 6 },
          large: { kind: 'strip', width: 92, hue: (hue + 2) % 6 },
        }
      : {
          small: { kind: 'size', emoji, scale: 0.45 },
          middle: { kind: 'size', emoji, scale: 0.72 },
          large: { kind: 'size', emoji, scale: 1.1 },
        };
    return {
      display: strips ? '📏' : '🔎',
      prompt: `Which one is the ${word}?`,
      options: shuffle(['small', 'middle', 'large']),
      answer: big ? 'large' : 'small',
      art,
      say: `Which one is the ${word}?`,
      hint: () => `Look at all three. Find the ${word}.`,
      sayAfter: `Yes, that is the ${word}.`,
    };
  },

  oddOneOut: () => {
    const [group, other] = shuffle(SORT_GROUPS);
    const odd = pick(other.items);
    const pics = shuffle([odd, ...shuffle(group.items).slice(0, 3)]);
    return {
      display: '🤔',
      prompt: 'Which one does not belong?',
      options: pics.map(p => p[0]),
      answer: odd[0],
      art: emojiArt(pics),
      captions: 'after',
      say: 'Three of these go together. Which one does not belong?',
      hint: tapped => `${tapped}. That is ${group.one}, like the others.`,
      sayAfter: `${odd[0]}. That is not ${group.one}.`,
    };
  },

  // ─── Year 1 ─────────────────────────────────────────────────────────────────
  missingLetter: () => {
    const start = randInt(0, 22);
    const seq = ALPHABET.slice(start, start + 4);
    const gap = randInt(1, 2);
    return {
      display: seq.map((l, i) => (i === gap ? '_' : l)).join('  '),
      prompt: 'Which letter is missing?',
      options: withOthers(seq[gap], ALPHABET, 4),
      answer: seq[gap],
      bigOptions: true,
      say: 'Which letter is missing? Sing the alphabet to help you.',
      hint: () =>
        `What comes after ${seq[gap - 1].toUpperCase()} in the alphabet?`,
      sayAfter: seq.map(l => l.toUpperCase()).join(', '),
    };
  },

  middleSound: () => {
    const [word, emoji] = pick(CVC_WORDS);
    return {
      display: `${emoji}\n${word[0]} _ ${word[2]}`,
      prompt: 'Which letter goes in the middle?',
      options: withOthers(word[1], ['a', 'e', 'i', 'o', 'u'], 4).sort(),
      answer: word[1],
      bigOptions: true,
      say: `${word}. Which letter goes in the middle of ${word}?`,
      hint: () => `Say ${word} slowly. Listen to the middle.`,
      sayAfter: `${word[0].toUpperCase()}, ${word[1].toUpperCase()}, ${word[2].toUpperCase()}. ${word}.`,
    };
  },

  readWord: () => {
    const pics = shuffle(CVC_WORDS).slice(0, 4);
    const [word] = pick(pics);
    return {
      display: word,
      prompt: 'Read the word. Tap the picture!',
      options: pics.map(p => p[0]),
      answer: word,
      art: emojiArt(pics),
      captions: 'after',
      say: 'Sound out the word, then tap the picture.',
      hint: tapped => `That is ${tapped}. Look at each letter.`,
      sayAfter: `The word is ${word}.`,
    };
  },

  sightWords2: () => sightWordRound(SIGHT_WORDS_2, 4),

  countTap20: () => {
    const n = randInt(11, 20);
    return countRound(n, numbersNear(n, 4, 9, 22));
  },

  addUp: () => {
    const a = randInt(2, 9);
    const b = randInt(1, 6);
    const emoji = pick(COUNT_EMOJIS);
    return {
      display: `${emoji.repeat(a)}\n➕\n${emoji.repeat(b)}`,
      count: { emoji, rows: [a, b], plus: true },
      prompt: `${a} + ${b} = ?`,
      options: numbersNear(a + b, 4, 1, 18),
      answer: String(a + b),
      bigOptions: true,
      displayRow: true,
      say: `What is ${a} plus ${b}?`,
      hint: () => 'Touch each one and count them all.',
      sayAfter: `${a} plus ${b} equals ${a + b}.`,
    };
  },

  takeAway: () => {
    const a = randInt(3, 10);
    const b = randInt(1, a - 1);
    return {
      display: `${pick(COUNT_EMOJIS).repeat(a - b)}${'❌'.repeat(b)}`,
      prompt: `${a} − ${b} = ?`,
      options: numbersNear(a - b, 4, 0, 10),
      answer: String(a - b),
      bigOptions: true,
      displayRow: true,
      say: `There were ${a}. We take away ${b}. How many are left?`,
      hint: () => 'Count the ones that are not crossed out.',
      sayAfter: `${a} take away ${b} equals ${a - b}.`,
    };
  },

  numberBonds: () => {
    const total = pick([10, 10, 10, 20]);
    const a = randInt(1, total - 1);
    return {
      display: `${a}  +  ❓  =  ${total}`,
      prompt: `What goes with ${a} to make ${total}?`,
      options: numbersNear(total - a, 4, 0, total),
      answer: String(total - a),
      bigOptions: true,
      say: `${a} and what makes ${total}?`,
      hint: () => `Start at ${a} and count up to ${total}.`,
      sayAfter: `${a} and ${total - a} make ${total}.`,
    };
  },

  numberOrder: () => {
    const start = randInt(8, 48);
    const seq = [start, start + 1, start + 2];
    const gap = randInt(0, 2);
    const where = [
      `just before ${start + 1}`,
      `between ${start} and ${start + 2}`,
      `just after ${start + 1}`,
    ][gap];
    return {
      display: seq.map((n, i) => (i === gap ? '?' : n)).join(', '),
      prompt: `Which number comes ${where}?`,
      options: withOthers(
        String(seq[gap]),
        [start - 2, start - 1, start + 3, start + 4, seq[gap] + 10].map(String),
        4
      ),
      answer: String(seq[gap]),
      bigOptions: true,
      say: `Which number comes ${where}?`,
      hint: () => `Start at ${start - 1} and count up slowly.`,
      sayAfter: `${seq.join(', ')}.`,
    };
  },

  skipCount: () => {
    const step = pick([2, 5, 10]);
    const start = step * randInt(1, step === 2 ? 5 : step === 5 ? 6 : 5);
    const seq = [0, 1, 2, 3].map(i => start + i * step);
    const next = start + 4 * step;
    const wrong = [next + 1, next + step, next - 1, next + 2 * step];
    return {
      display: `${seq.join(', ')}, ?`,
      displayRow: true,
      prompt: `Counting by ${step}s. What comes next?`,
      options: withOthers(String(next), wrong.map(String), 4),
      answer: String(next),
      bigOptions: true,
      say: `Counting by ${step}s. ${seq.join(', ')}. What comes next?`,
      hint: () => `What is ${seq[3]} and ${step} more?`,
      sayAfter: `${seq.join(', ')}, ${next}.`,
    };
  },

  clockTime: () => {
    const hour = randInt(1, 12);
    const half = Math.random() < 0.4;
    const name = (h: number, isHalf: boolean) => {
      const wrapped = ((h + 11) % 12) + 1;
      return isHalf ? `half past ${wrapped}` : `${wrapped} o'clock`;
    };
    const answer = name(hour, half);
    return {
      display: '',
      prompt: 'What time is it?',
      options: shuffle([
        answer,
        name(hour, !half),
        name(hour + 1, half),
        name(hour + 6, half),
      ]),
      answer,
      visual: { kind: 'clock', hour, half },
      say: 'What time is it? Look at the short hand first.',
      hint: () =>
        half
          ? 'The long hand points to 6. That means half past.'
          : "The long hand points to 12. That means o'clock.",
      sayAfter: `It is ${answer}.`,
    };
  },

  weekDays: () => {
    const i = randInt(0, 6);
    const after = Math.random() < 0.65;
    const answer = DAYS[(i + (after ? 1 : 6)) % 7];
    const options = withOthers(
      answer,
      DAYS.filter(d => d !== DAYS[i]),
      4
    );
    const word = after ? 'after' : 'before';
    return {
      display: '📅',
      prompt: `What day comes just ${word} ${DAYS[i]}?`,
      options,
      answer,
      say: `What day comes just ${word} ${DAYS[i]}? ${list(options)}?`,
      hint: () => 'Say the days in order, starting from Monday.',
      sayAfter: `${answer} comes just ${word} ${DAYS[i]}.`,
    };
  },
};
