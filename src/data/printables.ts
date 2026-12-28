// Printable A4 PDF papers (made by scripts/printables, served from public/).
// Each collection is one dashboard card + page; each section is a subject.
import { palette } from '../theme/palette';

export interface PrintableSection {
  key: string;
  title: string;
  emoji: string;
  blurb: string;
  accent: string;
  bg: string;
  /** Button label, optional small second line, PDF path (relative to the site base). */
  items: { label: string; note?: string; file: string }[];
}

export interface PrintableCollection {
  title: string;
  intro: string;
  pageBg: string;
  muted: string;
  sections: PrintableSection[];
}

const range = (n: number) => Array.from({ length: n }, (_, i) => i + 1);

// The papers rotate through four formats (see scripts/printables/make_maths.py and make_english.py).
const ADVENTURES = ['School fair', 'Zoo day', 'Camping trip', 'Sports carnival', 'Farmers’ market'];
const mathsNote = (n: number) =>
  ['Speed + problems', 'NAPLAN style', 'Mixed styles', ADVENTURES[Math.floor((n - 3) / 4)]][n % 4];
const englishNote = (n: number) =>
  ['Text detective', 'NAPLAN Reading', 'NAPLAN Conventions', 'Mixed English'][n % 4];

// One spelling rule per day (see scripts/printables/make_neat.py).
const NEAT_DAYS = [
  'luckily, happily',
  'suddenly, quickly',
  'have, having',
  'making, writing',
  'running, stopped',
  'Rule mix-up',
  'cried, babies',
  'there, their, too',
  'said, because',
  'Show what you know',
];

export const year3Printables: PrintableCollection = {
  title: '🖨️ Printable Tests',
  intro:
    'Year 3 practice papers to print on A4. They test NAPLAN skills in four different formats, so no two papers in a row look the same, and include ★ challenge questions for extension. Maths and English papers take 40–45 minutes, plus a harder 15-minute Part 2 (English: vocabulary, fixing wrong words, grammar and neat punctuated writing; Maths: maths words, finding mistakes, harder problems and neat setting out). Answers are on the last page. Writing prompts take 40 minutes and end with a marking checklist. Neat Writing & Spelling has ten short day sheets, each with a page for the grown-up. Tap a paper to open it, then use Share → Print (iPad) or the print button (computer).',
  pageBg: `linear-gradient(160deg, ${palette.navy950} 0%, ${palette.brown650} 60%, ${palette.navy650} 100%)`,
  muted: palette.orange150,
  sections: [
    {
      key: 'maths',
      title: 'Year 3 Maths',
      emoji: '🔢',
      blurb: 'NAPLAN style · mixed question styles · maths adventures · speed round + problem solving',
      accent: palette.orange200,
      bg: palette.orange950,
      items: range(20).map(n => ({
        label: `Paper ${n}`,
        note: mathsNote(n),
        file: `printables/year3-maths-paper${n}.pdf`,
      })),
    },
    {
      key: 'english',
      title: 'Year 3 English',
      emoji: '📖',
      blurb: 'NAPLAN Reading · NAPLAN Conventions (spelling, grammar, punctuation) · mixed English · text detective',
      accent: palette.amber275,
      bg: palette.brown400,
      items: range(20).map(n => ({
        label: `Paper ${n}`,
        note: englishNote(n),
        file: `printables/year3-english-paper${n}.pdf`,
      })),
    },
    {
      key: 'writing',
      title: 'Year 3 Writing',
      emoji: '✍️',
      blurb: '40 min · NAPLAN-style story and persuasive prompts, with a planning page and a parent checklist',
      accent: palette.pink325,
      bg: palette.red750,
      items: range(10).map(n => ({
        label: `Prompt ${n}`,
        note: n % 2 ? 'Story' : 'Persuasive',
        file: `printables/year3-writing-prompt${n}.pdf`,
      })),
    },
    {
      key: 'neat',
      title: 'Neat Writing & Spelling',
      emoji: '✏️',
      blurb:
        '15–20 min a day · even spaces between words, one spelling rule a day, fixing mistakes and dictation',
      accent: palette.teal175,
      bg: palette.teal875,
      items: NEAT_DAYS.map((note, i) => ({
        label: `Day ${i + 1}`,
        note,
        file: `printables/neat-writing-day${i + 1}.pdf`,
      })),
    },
  ],
};

export const ocPrintables: PrintableCollection = {
  title: '🖨️ OC Printables',
  intro:
    'OC-style practice papers to print on A4, one step easier than the real test (a bridge from Year 3). Each set has the same three papers and times as the real OC test, with the answers and working on the last page. Tap a paper to open it, then use Share → Print (iPad) or the print button (computer).',
  pageBg: `linear-gradient(160deg, ${palette.navy950} 0%, ${palette.indigo950} 55%, ${palette.navy650} 100%)`,
  muted: palette.cyan400,
  sections: [
    {
      key: 'reading',
      title: 'Reading',
      emoji: '📚',
      blurb: '40 min · story, gap-fill, poem, missing sentences, extracts',
      accent: palette.cyan400,
      bg: palette.navy250,
      items: range(5).map(n => ({
        label: `Set ${n}`,
        file: `oc-printables/oc-set${n}-reading.pdf`,
      })),
    },
    {
      key: 'maths',
      title: 'Maths Reasoning',
      emoji: '🧮',
      blurb: '40 min · 30 problem-solving questions',
      accent: palette.purple225,
      bg: palette.purple825,
      items: range(5).map(n => ({
        label: `Set ${n}`,
        file: `oc-printables/oc-set${n}-maths.pdf`,
      })),
    },
    {
      key: 'thinking',
      title: 'Thinking Skills',
      emoji: '🧠',
      blurb: '30 min · critical thinking + puzzles',
      accent: palette.teal175,
      bg: palette.teal875,
      items: range(5).map(n => ({
        label: `Set ${n}`,
        file: `oc-printables/oc-set${n}-thinking.pdf`,
      })),
    },
  ],
};
