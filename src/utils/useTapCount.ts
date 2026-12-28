import { useState } from 'react';
import { speak } from './speak';

/** Touch things one at a time: each gets the next number, said aloud. */
export function useTapCount(muted: boolean, locked: boolean) {
  const [counted, setCounted] = useState<number[]>([]);
  const tap = (i: number) => {
    if (locked || counted.includes(i)) return;
    setCounted([...counted, i]);
    if (!muted) speak(String(counted.length + 1), 1);
  };
  /** the number given to item i, or 0 if it hasn't been touched */
  const numberOf = (i: number) => counted.indexOf(i) + 1;
  return { tap, numberOf };
}
