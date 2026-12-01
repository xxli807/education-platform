// Code Monkey progress, saved per level: best stars and the code last
// written there. Shared by the Code Monkey page and the dashboard card.

const PROGRESS_KEY = 'codeMonkeyProgress';

export type Progress = Record<string, { stars?: number; code?: string }>;

export function loadProgress(): Progress {
  try {
    return JSON.parse(localStorage.getItem(PROGRESS_KEY) || '{}');
  } catch {
    return {};
  }
}

export function saveProgress(progress: Progress) {
  try {
    localStorage.setItem(PROGRESS_KEY, JSON.stringify(progress));
  } catch {
    // storage full / private mode — progress just isn't remembered
  }
}

export const totalStars = (progress: Progress) =>
  Object.values(progress).reduce((n, p) => n + (p.stars ?? 0), 0);
