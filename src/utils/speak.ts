/** Held here so the browser can't throw it away before its "finished" event. */
let current: SpeechSynthesisUtterance | null = null;

/**
 * Read a prompt aloud (Australian English), replacing anything still speaking.
 * `onDone` runs when it finishes, but not if something else replaced it.
 */
export function speak(text: string, rate = 0.85, onDone?: () => void) {
  if (typeof window === 'undefined' || !window.speechSynthesis) return;
  const u = new SpeechSynthesisUtterance(text);
  current = u;
  window.speechSynthesis.cancel();
  u.lang = 'en-AU';
  u.rate = rate;
  u.onend = () => {
    if (current === u) onDone?.();
  };
  window.speechSynthesis.speak(u);
}

export function stopSpeaking() {
  current = null;
  if (typeof window === 'undefined' || !window.speechSynthesis) return;
  window.speechSynthesis.cancel();
}
