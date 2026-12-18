"""Shared helper: pick numeric distractors so the correct answer lands in a random position."""


def spread(correct, cands, rng, n):
    """Return n sorted ints containing `correct`, its position chosen at random.
    Distractors come from `cands` first, then near misses."""
    lows = [c for c in dict.fromkeys(cands) if isinstance(c, int) and 0 < c < correct]
    highs = [c for c in dict.fromkeys(cands) if isinstance(c, int) and c > correct]
    step = max(1, correct // 20) if correct >= 20 else 1
    k = 1
    while len(lows) < n or len(highs) < n:
        if correct - k * step > 0 and correct - k * step not in lows:
            lows.append(correct - k * step)
        if correct + k * step not in highs:
            highs.append(correct + k * step)
        k += 1
        if k > 200:
            break
    p = rng.randint(0, n - 1)
    p = min(p, len(lows))
    picked = lows[:p] + highs[: n - 1 - p]
    out = sorted(set(picked + [correct]))
    assert len(out) == n, (correct, cands, out)
    return out
