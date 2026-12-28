export type ShapeName =
  | 'circle'
  | 'square'
  | 'triangle'
  | 'rectangle'
  | 'oval'
  | 'star'
  | 'heart';

/** a drawn picture shown on the question card */
export type RoundVisual =
  | { kind: 'tenFrame'; n: number }
  | { kind: 'clock'; hour: number; half: boolean };

/** how an answer button is drawn, when it is not just its text */
export type OptionArt =
  | { kind: 'emoji'; emoji: string }
  | { kind: 'shape'; shape: ShapeName; turn: number; hue: number }
  | { kind: 'size'; emoji: string; scale: number }
  | { kind: 'strip'; width: number; hue: number };

export interface Round {
  /** big thing shown at the top of the card */
  display: string;
  /** instruction line */
  prompt: string;
  /** answer choices shown as big buttons */
  options: string[];
  /** the correct choice (must be one of options) */
  answer: string;
  /** render options in a larger font (letters/numbers) */
  bigOptions?: boolean;
  /** render the display in a smaller font (for word problems / sentences) */
  displaySmall?: boolean;
  /** render the display so a row of pictures fits on one line */
  displayRow?: boolean;
  visual?: RoundVisual;
  /** pictures the child can touch to count, drawn instead of `display` */
  count?: { emoji: string; rows: number[]; plus?: boolean };
  /** help after tapping a wrong card — must never give away the answer */
  hint?: (tapped: string) => string;
  /** read aloud when the round starts — must never give away the answer */
  say?: string;
  /** read aloud once answered, to teach the point */
  sayAfter?: string;
  /** picture for each option, keyed by option */
  art?: Record<string, OptionArt>;
  /** caption under a picture option: 'always', or only 'after' answering */
  captions?: 'always' | 'after';
  /** the answer is only spoken, so show this on the card if sound is off */
  spokenOnly?: string;
}
