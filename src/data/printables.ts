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
  /** Button label + PDF path (relative to the site base). */
  items: { label: string; file: string }[];
}

export interface PrintableCollection {
  title: string;
  intro: string;
  pageBg: string;
  muted: string;
  sections: PrintableSection[];
}

const range = (n: number) => Array.from({ length: n }, (_, i) => i + 1);

export const year3Printables: PrintableCollection = {
  title: '🖨️ Printable Tests',
  intro:
    'Year 3 practice papers to print on A4. Each paper takes about 45 minutes, and the answers are on the last page. Tap a paper to open it, then use Share → Print (iPad) or the print button (computer).',
  pageBg: `linear-gradient(160deg, ${palette.navy950} 0%, ${palette.brown650} 60%, ${palette.navy650} 100%)`,
  muted: palette.orange150,
  sections: [
    {
      key: 'maths',
      title: 'Year 3 Maths',
      emoji: '🔢',
      blurb: 'Part A NAPLAN-style · Part B Olympiad challenge',
      accent: palette.orange200,
      bg: palette.orange950,
      items: range(10).map(n => ({
        label: `Paper ${n}`,
        file: `printables/year3-maths-paper${n}.pdf`,
      })),
    },
    {
      key: 'english',
      title: 'Year 3 English',
      emoji: '📖',
      blurb: 'Reading · Spelling · Grammar · Challenge',
      accent: palette.amber275,
      bg: palette.brown400,
      items: range(10).map(n => ({
        label: `Paper ${n}`,
        file: `printables/year3-english-paper${n}.pdf`,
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
