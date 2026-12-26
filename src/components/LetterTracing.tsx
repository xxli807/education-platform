import { palette, withAlpha } from '../theme/palette';
import { Box, Button, IconButton, Typography } from '@mui/material';
import ArrowBackIosNewIcon from '@mui/icons-material/ArrowBackIosNew';
import ArrowForwardIosIcon from '@mui/icons-material/ArrowForwardIos';
import VolumeUpIcon from '@mui/icons-material/VolumeUp';
import ReplayIcon from '@mui/icons-material/Replay';
import {
  useCallback,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type PointerEvent,
} from 'react';
import { TRACE_GLYPHS } from '../data/tracePaths';
import { speak } from '../utils/speak';

type TraceMode = 'letters' | 'numbers';

/** emoji + word for each letter */
const LETTER_WORDS: [emoji: string, word: string][] = [
  ['🍎', 'Apple'],
  ['🐝', 'Bee'],
  ['🐱', 'Cat'],
  ['🐶', 'Dog'],
  ['🥚', 'Egg'],
  ['🐸', 'Frog'],
  ['🍇', 'Grapes'],
  ['🎩', 'Hat'],
  ['🍦', 'Ice cream'],
  ['🧃', 'Juice'],
  ['🪁', 'Kite'],
  ['🦁', 'Lion'],
  ['🌙', 'Moon'],
  ['👃', 'Nose'],
  ['🐙', 'Octopus'],
  ['🐷', 'Pig'],
  ['👑', 'Queen'],
  ['🤖', 'Robot'],
  ['☀️', 'Sun'],
  ['🐯', 'Tiger'],
  ['☂️', 'Umbrella'],
  ['🎻', 'Violin'],
  ['🐋', 'Whale'],
  ['🩻', 'X-ray'],
  ['🪀', 'Yo-yo'],
  ['🦓', 'Zebra'],
];

const NUMBER_WORDS = [
  'zero',
  'one',
  'two',
  'three',
  'four',
  'five',
  'six',
  'seven',
  'eight',
  'nine',
  'ten',
];

interface TraceItem {
  /** shown in the picker strip */
  label: string;
  /** traced side by side */
  glyphs: string[];
  caption: string;
  say: string;
  /** pops up when the tracing is finished */
  prize: string;
}

const TRACE_ITEMS: Record<TraceMode, TraceItem[]> = {
  letters: LETTER_WORDS.map(([emoji, word], i) => {
    const l = String.fromCharCode(65 + i);
    return {
      label: l,
      glyphs: [l, l.toLowerCase()],
      caption: `${emoji} ${l} is for ${word}`,
      say: `${l} is for ${word}.`,
      prize: emoji,
    };
  }),
  numbers: NUMBER_WORDS.map((word, n) => ({
    label: String(n),
    // practise each digit twice; ten already has two digits
    glyphs: n === 10 ? ['1', '0'] : [String(n), String(n)],
    caption: `${n} ${word}`,
    say: `${word}.`,
    prize: n === 0 ? '👏' : '🎈'.repeat(n),
  })),
};

/** who drives along the letter, and the trail they leave */
const FRIENDS: { emoji: string; name: string; color: string }[] = [
  { emoji: '🦄', name: 'Unicorn', color: 'rainbow' },
  { emoji: '🚗', name: 'Car', color: palette.red425 },
  { emoji: '🐸', name: 'Frog', color: palette.green550 },
  { emoji: '🚀', name: 'Rocket', color: palette.purple425 },
  { emoji: '🐬', name: 'Dolphin', color: palette.blue675 },
];

const RAINBOW = [
  palette.red425,
  palette.orange525,
  palette.amber625,
  palette.green550,
  palette.blue675,
  palette.purple425,
];

/** distance between checkpoints along a stroke, in sheet units */
const STEP = 3;
/** how far a little finger may wander off the line */
const REACH = 20;
/** how many checkpoints ahead a finger can move in one go */
const LOOK_AHEAD = 6;
const GLYPH_GAP = 40;
const PAD = 22;

interface Point {
  x: number;
  y: number;
}
interface Stroke {
  d: string;
  dx: number;
  points: Point[];
  length: number;
}

/** lay the glyphs side by side and sample checkpoints along every stroke */
function layOut(glyphs: string[]): { strokes: Stroke[]; width: number } {
  const probe = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  const strokes: Stroke[] = [];
  let dx = PAD;
  for (const name of glyphs) {
    const glyph = TRACE_GLYPHS[name];
    for (const d of glyph.strokes) {
      probe.setAttribute('d', d);
      const length = probe.getTotalLength();
      const count = Math.max(1, Math.round(length / STEP));
      const points = Array.from({ length: count + 1 }, (_, i) => {
        const p = probe.getPointAtLength((length * i) / count);
        return { x: p.x + dx, y: p.y };
      });
      strokes.push({ d, dx, points, length });
    }
    dx += glyph.width + GLYPH_GAP;
  }
  return { strokes, width: dx - GLYPH_GAP + PAD };
}

const doneKey = (mode: TraceMode) => `traceDone-${mode}`;

function LetterTracing({
  mode = 'letters',
  muted,
  onStar,
}: {
  mode?: TraceMode;
  muted: boolean;
  /** called each time a letter or number is finished */
  onStar: () => void;
}) {
  const items = TRACE_ITEMS[mode];
  const rainbowId = useId();
  const svgRef = useRef<SVGSVGElement>(null);
  const stripRef = useRef<HTMLDivElement>(null);
  /** last finger position while it is following the line, else null */
  const finger = useRef<Point | null>(null);
  /** live progress; state mirrors it for drawing */
  const live = useRef({ stroke: 0, at: 0 });

  const [index, setIndex] = useState(0);
  const [progress, setProgress] = useState({ stroke: 0, at: 0 });
  const [touching, setTouching] = useState(false);
  const [friend, setFriend] = useState(FRIENDS[0]);
  const [traced, setTraced] = useState<string[]>(() =>
    (localStorage.getItem(doneKey(mode)) || '').split(',').filter(Boolean)
  );

  const { label, glyphs, caption, say, prize } = items[index];
  const { strokes, width } = useMemo(() => layOut(glyphs), [glyphs]);
  const finished = progress.stroke >= strokes.length;
  const current = finished ? null : strokes[progress.stroke];
  const head = current?.points[progress.at];
  const ink = friend.color === 'rainbow' ? `url(#${rainbowId})` : friend.color;

  const restart = useCallback(() => {
    live.current = { stroke: 0, at: 0 };
    finger.current = null;
    setProgress({ stroke: 0, at: 0 });
    setTouching(false);
  }, []);

  const goTo = (i: number) => {
    setIndex((i + items.length) % items.length);
    restart();
  };

  useEffect(() => {
    if (!muted) speak(say);
  }, [say, muted]);

  // keep the chosen one visible in the picker strip
  useEffect(() => {
    stripRef.current?.children[index]?.scrollIntoView({
      behavior: 'smooth',
      inline: 'center',
      block: 'nearest',
    });
  }, [index]);

  const toSheet = (e: PointerEvent): Point | null => {
    const matrix = svgRef.current?.getScreenCTM();
    if (!matrix) return null;
    const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(
      matrix.inverse()
    );
    return { x: p.x, y: p.y };
  };

  const finishAll = () => {
    onStar();
    if (!muted) speak(`Well done! ${say}`);
    setTraced(before => {
      if (before.includes(label)) return before;
      const next = [...before, label];
      localStorage.setItem(doneKey(mode), next.join(','));
      return next;
    });
  };

  /** move the friend along the current stroke if the finger is close enough */
  const follow = (p: Point) => {
    const pos = live.current;
    const { points } = strokes[pos.stroke];
    let best = pos.at;
    let bestGap = Infinity;
    const last = Math.min(points.length - 1, pos.at + LOOK_AHEAD);
    for (let i = pos.at; i <= last; i++) {
      const gap = Math.hypot(points[i].x - p.x, points[i].y - p.y);
      if (gap < bestGap) {
        bestGap = gap;
        best = i;
      }
    }
    if (bestGap <= REACH) pos.at = best;
    // close enough to the end counts: small fingers stop short
    if (pos.at < points.length - 2 || bestGap > REACH) return false;
    pos.stroke += 1;
    pos.at = 0;
    return true;
  };

  const startDraw = (e: PointerEvent<SVGSVGElement>) => {
    if (finished || finger.current) return;
    const p = toSheet(e);
    if (!p || !head) return;
    // must begin at the friend, so strokes start in the right place
    if (Math.hypot(head.x - p.x, head.y - p.y) > REACH * 1.4) return;
    e.currentTarget.setPointerCapture(e.pointerId);
    finger.current = p;
    setTouching(true);
    // a dot (on i and j) is just a tap
    if (current!.length < STEP * 2) {
      live.current = { stroke: live.current.stroke + 1, at: 0 };
      endStroke();
    }
  };

  const endStroke = () => {
    finger.current = null;
    setTouching(false);
    setProgress({ ...live.current });
    if (live.current.stroke >= strokes.length) finishAll();
  };

  const draw = (e: PointerEvent<SVGSVGElement>) => {
    const from = finger.current;
    const to = from && toSheet(e);
    if (!from || !to) return;
    // walk the gap in small steps so quick swipes still count
    const steps = Math.max(
      1,
      Math.ceil(Math.hypot(to.x - from.x, to.y - from.y) / STEP)
    );
    for (let i = 1; i <= steps; i++) {
      const done = follow({
        x: from.x + ((to.x - from.x) * i) / steps,
        y: from.y + ((to.y - from.y) * i) / steps,
      });
      if (done) return endStroke();
    }
    finger.current = to;
    setProgress({ ...live.current });
  };

  const stopDraw = () => {
    finger.current = null;
    setTouching(false);
  };

  const roundButton = {
    minWidth: 48,
    minHeight: 48,
    bgcolor: withAlpha(palette.white, 0.8),
    '&:hover': { bgcolor: palette.white },
  };
  const arrow = {
    ...roundButton,
    color: palette.purple625,
    border: `3px solid ${palette.magenta25}`,
  };

  return (
    <Box sx={{ position: 'relative', zIndex: 1, maxWidth: 860, mx: 'auto' }}>
      <style>{`
        @keyframes traceStart { 0%,100% { transform: scale(1); } 50% { transform: scale(1.25); } }
        @keyframes tracePrize { 0% { transform: scale(0); } 60% { transform: scale(1.25) rotate(8deg); } 100% { transform: scale(1); } }
        @keyframes traceConfetti { 0% { transform: translateY(-40px) rotate(0); opacity: 1; } 100% { transform: translateY(420px) rotate(320deg); opacity: 0; } }
      `}</style>

      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          gap: 1,
          mb: 1,
        }}
      >
        <Typography
          sx={{
            fontWeight: 900,
            fontSize: { xs: '1.4rem', sm: '1.8rem' },
            color: palette.purple625,
            textShadow: `1px 1px 0 ${palette.white}`,
          }}
        >
          {caption}
        </Typography>
        <IconButton
          onClick={() => speak(say)}
          aria-label={`Hear ${label}`}
          sx={{
            ...roundButton,
            color: palette.teal725,
            border: `3px solid ${palette.teal375}`,
          }}
        >
          <VolumeUpIcon />
        </IconButton>
      </Box>

      {/* tracing sheet with prev/next arrows */}
      <Box
        sx={{ display: 'flex', alignItems: 'center', gap: { xs: 0.5, sm: 1 } }}
      >
        <IconButton
          onClick={() => goTo(index - 1)}
          aria-label="Previous"
          sx={arrow}
        >
          <ArrowBackIosNewIcon />
        </IconButton>

        <Box
          sx={{
            position: 'relative',
            flex: 1,
            minWidth: 0,
            height: { xs: 300, sm: 'min(480px, 55vh)' },
            borderRadius: '24px',
            border: `5px solid ${palette.white}`,
            boxShadow: `0 10px 26px ${withAlpha(palette.black, 0.15)}`,
            overflow: 'hidden',
            bgcolor: palette.white,
          }}
        >
          <svg
            ref={svgRef}
            viewBox={`0 -24 ${width} 188`}
            role="img"
            aria-label={`Trace ${glyphs.join(' ')}`}
            style={{
              width: '100%',
              height: '100%',
              display: 'block',
              touchAction: 'none',
              userSelect: 'none',
              WebkitUserSelect: 'none',
            }}
            onPointerDown={startDraw}
            onPointerMove={draw}
            onPointerUp={stopDraw}
            onPointerCancel={stopDraw}
          >
            <defs>
              <linearGradient
                id={rainbowId}
                gradientUnits="userSpaceOnUse"
                x1="0"
                y1="0"
                x2="0"
                y2="150"
              >
                {RAINBOW.map((c, i) => (
                  <stop
                    key={c}
                    offset={i / (RAINBOW.length - 1)}
                    stopColor={c}
                  />
                ))}
              </linearGradient>
            </defs>

            {/* handwriting lines: sky, middle, grass (wider than the sheet) */}
            {[
              { y: 0, c: palette.blue350 },
              { y: 50, c: palette.slate400, dash: '6 6' },
              { y: 100, c: palette.green550 },
            ].map(l => (
              <line
                key={l.y}
                x1={-600}
                x2={width + 600}
                y1={l.y}
                y2={l.y}
                stroke={withAlpha(l.c, 0.6)}
                strokeWidth={1.2}
                strokeDasharray={l.dash}
              />
            ))}

            {/* the road for every stroke, then its dashes */}
            {[
              { w: 17, c: palette.purple100, dash: undefined },
              { w: 1.4, c: palette.purple425, dash: '1 6' },
            ].map(layer =>
              strokes.map((s, i) => (
                <path
                  key={`${layer.w}-${i}`}
                  d={s.d}
                  transform={`translate(${s.dx} 0)`}
                  fill="none"
                  stroke={layer.c}
                  strokeWidth={layer.w}
                  strokeDasharray={layer.dash}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              ))
            )}

            {/* the trail so far */}
            {strokes.slice(0, progress.stroke + 1).map((s, i) => {
              const to =
                i < progress.stroke ? s.points.length : progress.at + 1;
              if (to < 2) return null;
              return (
                <polyline
                  key={i}
                  points={s.points
                    .slice(0, to)
                    .map(p => `${p.x},${p.y}`)
                    .join(' ')}
                  fill="none"
                  stroke={ink}
                  strokeWidth={15}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              );
            })}

            {current && head && (
              <>
                {/* a ghost finger shows which way to go */}
                {!touching && current.length > STEP * 2 && (
                  <g
                    key={`${label}-${progress.stroke}-${progress.at}`}
                    aria-hidden
                  >
                    <circle r="7" fill={withAlpha(palette.amber625, 0.85)}>
                      <animateMotion
                        dur={`${Math.max(1.4, current.length / 70)}s`}
                        repeatCount="indefinite"
                        path={`M${current.points
                          .slice(progress.at)
                          .map(p => `${p.x} ${p.y}`)
                          .join('L')}`}
                      />
                    </circle>
                  </g>
                )}
                <circle
                  cx={head.x}
                  cy={head.y}
                  r="12"
                  fill={withAlpha(palette.green400, 0.9)}
                  stroke={palette.white}
                  strokeWidth="2"
                  style={{
                    transformBox: 'fill-box',
                    transformOrigin: 'center',
                    animation: touching
                      ? 'none'
                      : 'traceStart 1s ease-in-out infinite',
                  }}
                />
                <text
                  x={head.x}
                  y={head.y}
                  fontSize="17"
                  textAnchor="middle"
                  dominantBaseline="central"
                >
                  {friend.emoji}
                </text>
              </>
            )}
          </svg>

          {finished && (
            <Box
              sx={{
                position: 'absolute',
                inset: 0,
                display: 'flex',
                flexDirection: 'column',
                // on the left, clear of the tails on g, j, p, q and y
                alignItems: 'flex-start',
                justifyContent: 'flex-end',
                p: 1.5,
                pointerEvents: 'none',
              }}
            >
              {['🎉', '⭐', '🎊', '💛', '⭐', '🎉', '💜', '⭐'].map((e, i) => (
                <Box
                  key={i}
                  aria-hidden
                  sx={{
                    position: 'absolute',
                    top: 0,
                    left: `${6 + i * 12}%`,
                    fontSize: '1.8rem',
                    animation: `traceConfetti ${1.6 + (i % 3) * 0.4}s ease-in ${(i % 4) * 0.15}s both`,
                  }}
                >
                  {e}
                </Box>
              ))}
              <Box
                aria-hidden
                sx={{
                  position: 'absolute',
                  top: 6,
                  right: 12,
                  maxWidth: '55%',
                  textAlign: 'right',
                  fontSize: [...prize].length > 3 ? '1.5rem' : '3.2rem',
                  lineHeight: 1.1,
                  animation: 'tracePrize 0.6s ease both',
                }}
              >
                {prize}
              </Box>
              <Button
                onClick={() => goTo(index + 1)}
                sx={{
                  pointerEvents: 'auto',
                  minHeight: 56,
                  px: { xs: 2, sm: 4 },
                  borderRadius: '999px',
                  textTransform: 'none',
                  fontWeight: 900,
                  fontSize: '1.2rem',
                  color: palette.white,
                  background: `linear-gradient(150deg, ${palette.magenta325}, ${palette.purple475})`,
                  border: `3px solid ${palette.white}`,
                  boxShadow: `0 6px 0 ${withAlpha(palette.black, 0.15)}`,
                }}
              >
                Next ➡️
              </Button>
            </Box>
          )}
        </Box>

        <IconButton
          onClick={() => goTo(index + 1)}
          aria-label="Next"
          sx={arrow}
        >
          <ArrowForwardIosIcon />
        </IconButton>
      </Box>

      {/* pick a friend + try again */}
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          gap: { xs: 0.75, sm: 1.5 },
          mt: 2,
        }}
      >
        {FRIENDS.map(f => (
          <Box
            key={f.name}
            component="button"
            type="button"
            aria-label={`Trace with the ${f.name}`}
            aria-pressed={friend === f}
            onClick={() => setFriend(f)}
            sx={{
              width: { xs: 48, sm: 56 },
              height: { xs: 48, sm: 56 },
              p: 0,
              borderRadius: '50%',
              fontSize: '1.7rem',
              cursor: 'pointer',
              bgcolor: palette.white,
              border: `5px solid ${f.color === 'rainbow' ? palette.pink325 : f.color}`,
              opacity: friend === f ? 1 : 0.6,
              transform: friend === f ? 'scale(1.12)' : 'none',
              transition: 'transform 0.15s',
              '&:focus-visible': {
                outline: `3px solid ${palette.purple675}`,
                outlineOffset: 2,
              },
            }}
          >
            {f.emoji}
          </Box>
        ))}
        <IconButton
          onClick={restart}
          aria-label="Wipe and trace again"
          sx={{
            ...roundButton,
            color: palette.orange575,
            border: `3px solid ${palette.amber625}`,
          }}
        >
          <ReplayIcon />
        </IconButton>
      </Box>

      {/* picker strip; finished ones wear a star */}
      <Box
        ref={stripRef}
        sx={{
          display: 'flex',
          gap: 0.75,
          mt: 2,
          pt: 1,
          pb: 1,
          overflowX: 'auto',
          // never 'center': centring an overflowing flex row clips the
          // leading letters with no way to scroll back to them
          justifyContent: 'flex-start',
          '&::after, &::before': { content: '""', mx: 'auto' },
        }}
      >
        {items.map(({ label: l }, i) => {
          const done = traced.includes(l);
          return (
            <Box
              key={l}
              component="button"
              type="button"
              aria-label={`Trace ${l}${done ? ', done' : ''}`}
              onClick={() => goTo(i)}
              sx={{
                position: 'relative',
                flexShrink: 0,
                width: 46,
                height: 46,
                p: 0,
                borderRadius: '12px',
                fontFamily: 'inherit',
                fontWeight: 900,
                fontSize: '1.15rem',
                cursor: 'pointer',
                color: i === index ? palette.white : palette.purple625,
                background:
                  i === index
                    ? `linear-gradient(150deg, ${palette.magenta325}, ${palette.purple475})`
                    : done
                      ? palette.amber100
                      : withAlpha(palette.white, 0.8),
                border: `2px solid ${i === index ? palette.purple475 : palette.magenta25}`,
                '&:focus-visible': {
                  outline: `3px solid ${palette.purple675}`,
                  outlineOffset: 1,
                },
              }}
            >
              {l}
              {done && (
                <Box
                  component="span"
                  aria-hidden
                  sx={{
                    position: 'absolute',
                    top: -9,
                    right: -5,
                    fontSize: '0.9rem',
                  }}
                >
                  ⭐
                </Box>
              )}
            </Box>
          );
        })}
      </Box>
    </Box>
  );
}

export default LetterTracing;
