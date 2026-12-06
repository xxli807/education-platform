import { palette, withAlpha } from '../theme/palette';
import {
  Fragment,
  useCallback,
  useEffect,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
  type ChangeEvent,
  type ReactNode,
  type RefObject,
  type SyntheticEvent,
  type UIEvent,
} from 'react';
import { useNavigate } from '@tanstack/react-router';
import { keyframes } from '@emotion/react';
import { Box, Button, IconButton, Typography } from '@mui/material';
import ArrowBackIcon from '@mui/icons-material/ArrowBack';
import {
  LEVELS,
  WORLDS,
  type Command,
  type Level,
  type World,
} from '../data/codeMonkeyLevels';
import {
  caretLine,
  codeWithoutComments,
  compile,
  countCodeLines,
  definedTricks,
  deleteLine,
  indentLine,
  insertCommand,
  insertElse,
  posKey,
  setNumberNear,
  simulate,
  starsFor,
  type Edit,
  type Frame,
  type LevelMap,
} from '../utils/codeMonkey';
import {
  loadProgress,
  saveProgress,
  totalStars,
  type Progress,
} from '../utils/codeMonkeyProgress';

const isUnlocked = (progress: Progress, index: number) =>
  index === 0 || !!progress[LEVELS[index - 1].id]?.stars;

const levelsOf = (worldId: number) => LEVELS.filter(l => l.world === worldId);
/** Every level in the world solved: the world's badge is earned. */
const worldDone = (progress: Progress, worldId: number) =>
  levelsOf(worldId).every(l => !!progress[l.id]?.stars);
/** Every level in the world on 3 stars: the badge turns gold. */
const worldGold = (progress: Progress, worldId: number) =>
  levelsOf(worldId).every(l => progress[l.id]?.stars === 3);
const allDone = (progress: Progress) =>
  LEVELS.every(l => !!progress[l.id]?.stars);

/** The logged-in child's name, for the cheers and the certificate. */
function playerName(): string {
  try {
    const name = JSON.parse(localStorage.getItem('user') || '{}').username;
    return typeof name === 'string' && name.trim() ? name.trim() : 'Coder';
  } catch {
    return 'Coder';
  }
}

const pick = <T,>(list: T[]): T =>
  list[Math.floor(Math.random() * list.length)];

/** A fresh cheer for each win, bigger for 3 stars. */
function cheerFor(stars: number, name: string): string {
  return stars === 3
    ? pick([
        `Banana-tastic, ${name}! 🍌`,
        `${name}, you’re a coding superstar! 🌟`,
        'Perfect code — the monkey is doing a happy dance! 💃',
        'Genius! Short and smart code! 🧠',
        'Wow! You think like a real programmer! 💻',
        `Super-duper, ${name}! ⭐⭐⭐`,
      ])
    : pick([
        `You did it, ${name}! 🎉`,
        'Yum! All the bananas! 🍌',
        'Great job — the monkey is full! 😋',
        'Nice coding! The monkey says thank you! 🐵',
      ]);
}

/** Encouragement for the first few tries that don't work out. */
const KEEP_GOING = [
  'Every coder fixes mistakes — that’s how you learn! 💪',
  'So close! Look at the line in red and try again. 🔍',
  'Don’t give up — real programmers try lots of times! 🚀',
];

const C = {
  pageBg: `linear-gradient(160deg, ${palette.navy950} 0%, ${palette.green950} 55%, ${palette.teal950} 100%)`,
  panel: withAlpha(palette.white, 0.06),
  border: withAlpha(palette.green250, 0.35),
  heading: palette.amber450,
  text: palette.green25,
  muted: palette.green200,
  grassA: palette.green275,
  grassB: palette.green325,
  water: palette.teal600,
  codeBg: palette.navy800,
  gutter: palette.navy650,
  codeText: palette.green25,
  active: palette.amber450,
  error: palette.red425,
};

const STEP_MS = { normal: 420, fast: 160 };

/** **bold** and `code` in level text. */
function rich(text: string): ReactNode {
  return text.split(/(\*\*[^*]+\*\*|`[^`]+`)/).map((part, i) =>
    part.startsWith('**') ? (
      <strong key={i}>{part.slice(2, -2)}</strong>
    ) : part.startsWith('`') ? (
      <Box
        key={i}
        component="code"
        sx={{
          px: 0.6,
          py: 0.1,
          borderRadius: '6px',
          bgcolor: withAlpha(palette.black, 0.35),
          color: C.active,
          fontFamily: 'ui-monospace, Menlo, monospace',
          fontWeight: 700,
        }}
      >
        {part.slice(1, -1)}
      </Box>
    ) : (
      <Fragment key={i}>{part}</Fragment>
    )
  );
}

function Stars({ n, size = '1rem' }: { n: number; size?: string }) {
  return (
    <Box
      component="span"
      aria-label={`${n} of 3 stars`}
      sx={{ fontSize: size, letterSpacing: '1px', whiteSpace: 'nowrap' }}
    >
      {[1, 2, 3].map(i => (
        <Box
          component="span"
          key={i}
          sx={{ opacity: i <= n ? 1 : 0.25 }}
          aria-hidden
        >
          ⭐
        </Box>
      ))}
    </Box>
  );
}

// ─── Level select ────────────────────────────────────────────────────────────

const continueSx = {
  py: 1.5,
  borderRadius: '16px',
  textTransform: 'none',
  fontWeight: 900,
  fontSize: '1.15rem',
  color: palette.white,
  bgcolor: palette.green575,
  border: `2px solid ${palette.green350}`,
  '&:hover': { bgcolor: palette.green625 },
};

function LevelSelect({
  progress,
  onOpen,
}: {
  progress: Progress;
  onOpen: (index: number) => void;
}) {
  // The first unlocked level without stars — where Lucas carries on.
  const nextUp = LEVELS.findIndex(
    (l, i) => isUnlocked(progress, i) && !progress[l.id]?.stars
  );
  return (
    <Box>
      {nextUp >= 0 && (
        <Button
          onClick={() => onOpen(nextUp)}
          fullWidth
          sx={{
            ...continueSx,
            mb: 2,
          }}
        >
          ▶ {nextUp === 0 ? 'Start' : 'Continue'}: {LEVELS[nextUp].id} ·{' '}
          {LEVELS[nextUp].title}
        </Button>
      )}
      {allDone(progress) && (
        <Box
          sx={{
            mb: 2,
            p: 2.5,
            borderRadius: '18px',
            textAlign: 'center',
            color: C.text,
            bgcolor: withAlpha(palette.amber450, 0.1),
            border: `3px double ${palette.amber450}`,
          }}
        >
          <Typography
            sx={{ fontWeight: 900, fontSize: '1.4rem', color: C.heading }}
          >
            🏆 Code Master Certificate
          </Typography>
          <Typography sx={{ mt: 0.5 }}>
            This certifies that <strong>{playerName()}</strong> finished all{' '}
            {LEVELS.length} Code Monkey levels and earned {totalStars(progress)}{' '}
            stars!
          </Typography>
        </Box>
      )}
      <BadgeShelf progress={progress} />
      <Box
        sx={{
          mb: 3,
          p: 2,
          borderRadius: '16px',
          bgcolor: C.panel,
          border: `1px solid ${C.border}`,
          color: C.text,
        }}
      >
        <Typography sx={{ fontWeight: 800, color: C.heading, mb: 0.5 }}>
          How to play 🍌
        </Typography>
        <Typography sx={{ fontSize: '0.95rem' }}>
          Write code to help the monkey eat every banana. Tap the command
          buttons to add code, change the numbers, then press{' '}
          <strong>▶ Run</strong>. Shorter code earns more stars!
        </Typography>
      </Box>
      {WORLDS.map(world => {
        const levels = LEVELS.map((l, i) => ({ l, i })).filter(
          ({ l }) => l.world === world.id
        );
        return (
          <Box
            key={world.id}
            sx={{
              mb: 3,
              p: { xs: 2, sm: 2.5 },
              borderRadius: '18px',
              bgcolor: C.panel,
              border: `1px solid ${C.border}`,
            }}
          >
            <Typography
              sx={{ color: C.heading, fontWeight: 900, fontSize: '1.25rem' }}
            >
              {world.emoji} World {world.id}: {world.title}
            </Typography>
            <Typography sx={{ color: C.muted, mb: 2 }}>
              {rich(world.blurb)}
            </Typography>
            <Box
              sx={{
                display: 'grid',
                gridTemplateColumns: {
                  xs: 'repeat(2, 1fr)',
                  sm: 'repeat(3, 1fr)',
                  md: 'repeat(5, 1fr)',
                },
                gap: 1.5,
              }}
            >
              {levels.map(({ l, i }) => {
                const open = isUnlocked(progress, i);
                const stars = progress[l.id]?.stars ?? 0;
                return (
                  <Button
                    key={l.id}
                    disabled={!open}
                    onClick={() => onOpen(i)}
                    aria-label={`Level ${l.id}: ${l.title}${open ? '' : ' (locked)'}`}
                    sx={{
                      flexDirection: 'column',
                      gap: 0.5,
                      py: 1.5,
                      borderRadius: '14px',
                      textTransform: 'none',
                      color: C.text,
                      bgcolor: stars
                        ? withAlpha(palette.green425, 0.25)
                        : withAlpha(palette.white, 0.08),
                      border: `2px solid ${stars ? palette.green350 : withAlpha(palette.white, 0.15)}`,
                      '&:hover': { bgcolor: withAlpha(palette.green425, 0.35) },
                      '&.Mui-disabled': {
                        color: withAlpha(palette.white, 0.35),
                        bgcolor: withAlpha(palette.black, 0.2),
                      },
                    }}
                  >
                    <Typography sx={{ fontWeight: 900, fontSize: '1.2rem' }}>
                      {open ? l.id : '🔒'}
                    </Typography>
                    <Typography sx={{ fontSize: '0.8rem', lineHeight: 1.2 }}>
                      {l.title}
                    </Typography>
                    {open && <Stars n={stars} size="0.85rem" />}
                  </Button>
                );
              })}
            </Box>
          </Box>
        );
      })}
    </Box>
  );
}

// ─── Board ───────────────────────────────────────────────────────────────────

const DIR_INDEX = { N: 0, E: 1, S: 2, W: 3 } as const;

const happyBounce = keyframes`
  0%, 100% { transform: translateY(0) scale(1); }
  30% { transform: translateY(-22%) scale(1.15); }
  60% { transform: translateY(0) scale(0.95); }
`;

const bumpShake = keyframes`
  0%, 100% { transform: translate(0, 0); }
  20% { transform: translate(-6%, 0); }
  40% { transform: translate(6%, 0); }
  60% { transform: translate(-4%, 0); }
  80% { transform: translate(4%, 0); }
`;

function Board({
  map,
  frame,
  trail,
  stepMs,
  celebrate,
}: {
  map: LevelMap;
  frame: Frame | null;
  trail: Set<string>;
  stepMs: number;
  /** The monkey bounces for joy after a win. */
  celebrate?: boolean;
}) {
  const boxRef = useRef<HTMLDivElement>(null);
  const [width, setWidth] = useState(0);
  useLayoutEffect(() => {
    const el = boxRef.current;
    if (!el) return;
    const measure = () => setWidth(el.clientWidth);
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  const cell = width / map.cols;
  const rocks = new Set(map.rocks.map(posKey));
  const eaten = new Set(frame?.eaten ?? []);
  const x = frame?.x ?? map.start.x;
  const y = frame?.y ?? map.start.y;
  const turns = DIR_INDEX[map.start.dir] + (frame?.spin ?? 0);
  const left = map.bananas.length - eaten.size;

  return (
    <Box
      sx={{
        // Short enough that the code editor fits on screen below it on an
        // upright iPad, so Lucas can watch the monkey and his code together.
        width: '100%',
        maxWidth: `calc(38dvh * ${map.cols} / ${map.rows})`,
        mx: 'auto',
        p: { xs: 0.75, sm: 1 },
        borderRadius: '18px',
        bgcolor: C.water,
        boxShadow: `inset 0 0 0 3px ${withAlpha(palette.white, 0.25)}`,
      }}
    >
      <Box
        ref={boxRef}
        role="img"
        aria-label={`Board ${map.cols} by ${map.rows}. ${left} banana${left === 1 ? '' : 's'} left.`}
        sx={{
          position: 'relative',
          width: '100%',
          aspectRatio: `${map.cols} / ${map.rows}`,
          borderRadius: '12px',
          overflow: 'hidden',
        }}
      >
        {Array.from({ length: map.rows * map.cols }, (_, i) => {
          const cx = i % map.cols;
          const cy = Math.floor(i / map.cols);
          const k = `${cx},${cy}`;
          const banana = map.bananas.some(b => b.x === cx && b.y === cy);
          return (
            <Box
              key={k}
              sx={{
                position: 'absolute',
                left: cx * cell,
                top: cy * cell,
                width: cell,
                height: cell,
                bgcolor: (cx + cy) % 2 ? C.grassA : C.grassB,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: cell * 0.62,
                lineHeight: 1,
                userSelect: 'none',
              }}
            >
              {rocks.has(k) && '🪨'}
              {banana && !eaten.has(k) && '🍌'}
              {!rocks.has(k) && !banana && trail.has(k) && (
                <Box
                  sx={{
                    width: cell * 0.16,
                    height: cell * 0.16,
                    borderRadius: '50%',
                    bgcolor: withAlpha(palette.brown400, 0.55),
                  }}
                />
              )}
            </Box>
          );
        })}

        {/* The monkey and the arrow that shows which way he faces */}
        <Box
          sx={{
            position: 'absolute',
            left: x * cell,
            top: y * cell,
            width: cell,
            height: cell,
            transition: `left ${stepMs}ms ease-in-out, top ${stepMs}ms ease-in-out`,
            zIndex: 2,
          }}
        >
          <Box
            key={frame?.bump ? `bump-${frame.line}` : 'still'}
            sx={{
              width: '100%',
              height: '100%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: cell * 0.66,
              lineHeight: 1,
              animation: frame?.bump
                ? `${bumpShake} 0.45s ease`
                : celebrate
                  ? `${happyBounce} 0.6s ease 4`
                  : 'none',
              '@media (prefers-reduced-motion: reduce)': { animation: 'none' },
            }}
          >
            {frame?.bump ? '🙊' : celebrate ? '🙌' : '🐵'}
          </Box>
          <Box
            aria-hidden
            sx={{
              position: 'absolute',
              inset: 0,
              transform: `rotate(${turns * 90}deg)`,
              transition: `transform ${stepMs}ms ease-in-out`,
              pointerEvents: 'none',
            }}
          >
            <Box
              sx={{
                position: 'absolute',
                left: '50%',
                top: '-2%',
                transform: 'translateX(-50%)',
                width: 0,
                height: 0,
                borderLeft: `${cell * 0.13}px solid transparent`,
                borderRight: `${cell * 0.13}px solid transparent`,
                borderBottom: `${cell * 0.18}px solid ${palette.amber775}`,
                filter: `drop-shadow(0 1px 1px ${withAlpha(palette.black, 0.5)})`,
              }}
            />
          </Box>
        </Box>
      </Box>
    </Box>
  );
}

// ─── Code editor ─────────────────────────────────────────────────────────────

const CODE_FONT = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace';
const LINE_HEIGHT = 1.7;

function CodeEditor({
  code,
  onChange,
  onCaret,
  textareaRef,
  activeLine,
  errorLine,
  readOnly,
}: {
  code: string;
  onChange: (code: string, caret: number) => void;
  onCaret: (caret: number) => void;
  textareaRef: RefObject<HTMLTextAreaElement | null>;
  activeLine?: number;
  errorLine?: number;
  readOnly: boolean;
}) {
  const gutterRef = useRef<HTMLDivElement>(null);
  const lineCount = Math.max(code.split('\n').length, 8);
  return (
    <Box
      sx={{
        display: 'flex',
        borderRadius: '14px',
        overflow: 'hidden',
        bgcolor: C.codeBg,
        border: `2px solid ${withAlpha(palette.green250, 0.4)}`,
        height: { xs: 230, sm: 270 },
        fontFamily: CODE_FONT,
        fontSize: '1.15rem',
        lineHeight: LINE_HEIGHT,
      }}
    >
      <Box
        ref={gutterRef}
        aria-hidden
        sx={{
          flexShrink: 0,
          width: 46,
          py: 1,
          overflow: 'hidden',
          bgcolor: C.gutter,
          color: palette.slate400,
          textAlign: 'right',
          userSelect: 'none',
        }}
      >
        {Array.from({ length: lineCount }, (_, i) => {
          const n = i + 1;
          const tone =
            n === errorLine ? C.error : n === activeLine ? C.active : undefined;
          return (
            <Box
              key={n}
              sx={{
                pr: 1,
                color: tone ?? 'inherit',
                fontWeight: tone ? 900 : 400,
                bgcolor: tone ? withAlpha(tone, 0.18) : 'transparent',
              }}
            >
              {n === activeLine ? '▶' : n}
            </Box>
          );
        })}
      </Box>
      <Box
        component="textarea"
        ref={textareaRef}
        value={code}
        readOnly={readOnly}
        spellCheck={false}
        autoCapitalize="off"
        autoCorrect="off"
        autoComplete="off"
        aria-label="Your code"
        placeholder="Tap a command below to start…"
        onChange={(e: ChangeEvent<HTMLTextAreaElement>) =>
          onChange(e.target.value, e.target.selectionStart)
        }
        onSelect={(e: SyntheticEvent<HTMLTextAreaElement>) =>
          onCaret(e.currentTarget.selectionStart)
        }
        onScroll={(e: UIEvent<HTMLTextAreaElement>) => {
          if (gutterRef.current) {
            gutterRef.current.scrollTop = e.currentTarget.scrollTop;
          }
        }}
        sx={{
          flex: 1,
          minWidth: 0,
          m: 0,
          py: 1,
          px: 1.5,
          border: 'none',
          outline: 'none',
          resize: 'none',
          bgcolor: 'transparent',
          color: C.codeText,
          caretColor: C.active,
          font: 'inherit',
          lineHeight: 'inherit',
          whiteSpace: 'pre',
          overflow: 'auto',
          tabSize: 2,
          '&::placeholder': { color: withAlpha(palette.white, 0.35) },
        }}
      />
    </Box>
  );
}

// ─── Command buttons ─────────────────────────────────────────────────────────

const COMMAND_BUTTONS: Record<
  Command,
  { label: string; code: string; color: string }
> = {
  step: { label: '👣 step', code: 'step 1', color: palette.green350 },
  turnLeft: { label: '↰ turn left', code: 'turn left', color: palette.blue425 },
  turnRight: {
    label: '↱ turn right',
    code: 'turn right',
    color: palette.blue425,
  },
  times: { label: '🔁 times', code: '3.times ->', color: palette.purple350 },
  trick: {
    label: '🧩 new trick',
    code: 'trick = ->',
    color: palette.magenta475,
  },
  setVar: { label: '📦 x = 1', code: 'x = 1', color: palette.teal600 },
  stepVar: { label: '👣 step x', code: 'step x', color: palette.teal600 },
  addVar: { label: '➕ x = x + 1', code: 'x = x + 1', color: palette.teal600 },
  until: {
    label: '🔄 until blocked',
    code: 'until blocked ->',
    color: palette.orange700,
  },
  ifBlocked: {
    label: '🤔 if blocked',
    code: 'if blocked ->',
    color: palette.gold650,
  },
  ifNotBlocked: {
    label: '🤔 if not blocked',
    code: 'if not blocked ->',
    color: palette.gold650,
  },
  else: { label: '↪ else', code: 'else ->', color: palette.gold650 },
};

/** A trick name not used yet: trick, then trick2, trick3… */
function freshTrickName(code: string) {
  const used = new Set(definedTricks(code));
  for (let i = 1; ; i++) {
    const name = i === 1 ? 'trick' : `trick${i}`;
    if (!used.has(name)) return name;
  }
}

const chipSx = (color: string) => ({
  minWidth: 0,
  minHeight: 46,
  px: 1.6,
  borderRadius: '12px',
  textTransform: 'none',
  fontWeight: 800,
  fontSize: '1rem',
  fontFamily: CODE_FONT,
  color: palette.white,
  bgcolor: withAlpha(color, 0.85),
  border: `2px solid ${color}`,
  '&:hover': { bgcolor: color },
  '&.Mui-disabled': {
    color: withAlpha(palette.white, 0.3),
    bgcolor: withAlpha(palette.white, 0.06),
    borderColor: withAlpha(palette.white, 0.1),
  },
});

// ─── Celebrations ────────────────────────────────────────────────────────────

const confettiFall = keyframes`
  0% { transform: translateY(-12vh) rotate(0deg); opacity: 1; }
  85% { opacity: 1; }
  100% { transform: translateY(105vh) rotate(540deg); opacity: 0; }
`;

const CONFETTI = ['🍌', '⭐', '🎉', '✨', '🌟', '🍌'];
// Spread out evenly-ish without randomness, so every win looks lively.
const PIECES = Array.from({ length: 28 }, (_, i) => ({
  emoji: CONFETTI[i % CONFETTI.length],
  left: (i * 37) % 100,
  delay: ((i * 7) % 10) * 0.07,
  duration: 1.9 + ((i * 13) % 10) * 0.09,
  size: 1.3 + ((i * 5) % 4) * 0.3,
}));

/** A shower of bananas and stars across the screen after a win. */
function Confetti() {
  return (
    <Box
      aria-hidden
      sx={{
        position: 'fixed',
        inset: 0,
        pointerEvents: 'none',
        overflow: 'hidden',
        zIndex: 1250,
        '@media (prefers-reduced-motion: reduce)': { display: 'none' },
      }}
    >
      {PIECES.map((p, i) => (
        <Box
          key={i}
          sx={{
            position: 'absolute',
            top: 0,
            left: `${p.left}%`,
            fontSize: `${p.size}rem`,
            opacity: 0,
            animation: `${confettiFall} ${p.duration}s ease-in ${p.delay}s 1 forwards`,
          }}
        >
          {p.emoji}
        </Box>
      ))}
    </Box>
  );
}

const awardPop = keyframes`
  0% { transform: scale(0.4) rotate(-12deg); opacity: 0; }
  60% { transform: scale(1.12) rotate(4deg); opacity: 1; }
  100% { transform: scale(1) rotate(0deg); }
`;

function BadgeIcon({
  world,
  gold,
  size = 72,
}: {
  world: World;
  gold?: boolean;
  size?: number;
}) {
  return (
    <Box
      sx={{
        width: size,
        height: size,
        mx: 'auto',
        borderRadius: '50%',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontSize: size * 0.5,
        bgcolor: gold
          ? withAlpha(palette.amber775, 0.25)
          : withAlpha(palette.white, 0.1),
        border: `${Math.max(3, size / 18)}px solid ${gold ? palette.amber775 : palette.green350}`,
        boxShadow: gold
          ? `0 0 18px ${withAlpha(palette.amber775, 0.6)}`
          : 'none',
      }}
    >
      {world.badge.emoji}
    </Box>
  );
}

/** The pop-up for a new badge, a gold badge, or finishing every level. */
function AwardDialog({
  award,
  onClose,
  onNext,
}: {
  award: Award;
  onClose: () => void;
  onNext?: () => void;
}) {
  const name = playerName();
  return (
    <Box
      role="dialog"
      aria-modal="true"
      aria-labelledby="award-title"
      onClick={onClose}
      sx={{
        position: 'fixed',
        inset: 0,
        zIndex: 1300,
        bgcolor: withAlpha(palette.black, 0.65),
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        p: 2,
      }}
    >
      <Box
        onClick={e => e.stopPropagation()}
        sx={{
          width: '100%',
          maxWidth: 420,
          p: 3,
          borderRadius: '24px',
          textAlign: 'center',
          color: C.text,
          background: `linear-gradient(160deg, ${palette.green875} 0%, ${palette.navy800} 100%)`,
          border: `3px solid ${palette.amber450}`,
          boxShadow: `0 12px 40px ${withAlpha(palette.black, 0.6)}`,
          animation: `${awardPop} 0.6s ease`,
          '@media (prefers-reduced-motion: reduce)': { animation: 'none' },
        }}
      >
        {award.badge && (
          <>
            <Typography
              id="award-title"
              sx={{
                color: C.heading,
                fontWeight: 900,
                fontSize: '1.5rem',
                mb: 1.5,
              }}
            >
              {award.gold ? '🌟 Gold badge!' : '🏅 New badge!'}
            </Typography>
            <BadgeIcon world={award.badge} gold={award.gold} size={110} />
            <Typography sx={{ mt: 1.5, fontWeight: 900, fontSize: '1.35rem' }}>
              {award.badge.badge.name}
            </Typography>
            <Typography sx={{ mt: 0.5, color: C.muted }}>
              {award.gold
                ? `Every level in World ${award.badge.id} on 3 stars. Amazing, ${name}!`
                : `You finished World ${award.badge.id}: ${award.badge.title}. Well done, ${name}!`}
            </Typography>
          </>
        )}
        {award.master && (
          <Box
            sx={{
              mt: award.badge ? 2.5 : 0,
              p: 2,
              borderRadius: '16px',
              bgcolor: withAlpha(palette.amber450, 0.12),
              border: `2px dashed ${palette.amber450}`,
            }}
          >
            <Typography
              id={award.badge ? undefined : 'award-title'}
              sx={{ fontWeight: 900, fontSize: '1.3rem', color: C.heading }}
            >
              🏆 Code Master Certificate
            </Typography>
            <Typography sx={{ mt: 0.5 }}>
              {name} finished all {LEVELS.length} Code Monkey levels!
            </Typography>
          </Box>
        )}
        <Box
          sx={{
            mt: 2.5,
            display: 'flex',
            gap: 1,
            justifyContent: 'center',
            flexWrap: 'wrap',
          }}
        >
          <Button onClick={onClose} sx={chipSx(palette.slate775)}>
            Yay! 🎉
          </Button>
          {onNext && (
            <Button onClick={onNext} sx={chipSx(palette.green575)}>
              Next level ▶
            </Button>
          )}
        </Box>
      </Box>
    </Box>
  );
}

/** Every world's badge: earned ones shine, gold for all 3 stars. */
function BadgeShelf({ progress }: { progress: Progress }) {
  const earned = WORLDS.filter(w => worldDone(progress, w.id)).length;
  return (
    <Box
      sx={{
        mb: 3,
        p: 2,
        borderRadius: '16px',
        bgcolor: C.panel,
        border: `1px solid ${C.border}`,
        color: C.text,
      }}
    >
      <Typography sx={{ fontWeight: 800, color: C.heading, mb: 1.5 }}>
        🏅 Your badges · {earned} of {WORLDS.length}
      </Typography>
      <Box
        sx={{
          display: 'grid',
          gridTemplateColumns: { xs: 'repeat(4, 1fr)', md: 'repeat(8, 1fr)' },
          gap: 1.5,
        }}
      >
        {WORLDS.map(w => {
          const done = worldDone(progress, w.id);
          const gold = worldGold(progress, w.id);
          return (
            <Box
              key={w.id}
              aria-label={`${w.badge.name} badge: ${done ? (gold ? 'gold' : 'earned') : 'not earned yet'}`}
              sx={{ textAlign: 'center', opacity: done ? 1 : 0.4 }}
            >
              {done ? (
                <BadgeIcon world={w} gold={gold} size={54} />
              ) : (
                <Box
                  sx={{
                    width: 54,
                    height: 54,
                    mx: 'auto',
                    borderRadius: '50%',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontSize: 24,
                    border: `3px dashed ${withAlpha(palette.white, 0.35)}`,
                  }}
                >
                  🔒
                </Box>
              )}
              <Typography
                sx={{
                  mt: 0.5,
                  fontSize: '0.75rem',
                  lineHeight: 1.2,
                  fontWeight: 700,
                }}
              >
                {w.badge.name}
              </Typography>
            </Box>
          );
        })}
      </Box>
    </Box>
  );
}

// ─── Lesson box ──────────────────────────────────────────────────────────────

/** The world's new idea with an example, open on the world's first level. */
function LessonBox({
  lesson,
  title,
  startOpen,
}: {
  lesson: { text: string; code: string };
  title: string;
  startOpen: boolean;
}) {
  const [open, setOpen] = useState(startOpen);
  return (
    <Box
      sx={{
        mb: 2,
        borderRadius: '16px',
        bgcolor: withAlpha(palette.amber450, 0.08),
        border: `2px solid ${withAlpha(palette.amber450, 0.45)}`,
        color: C.text,
        overflow: 'hidden',
      }}
    >
      <Button
        onClick={() => setOpen(o => !o)}
        aria-expanded={open}
        fullWidth
        sx={{
          justifyContent: 'space-between',
          px: 2,
          py: 1.25,
          color: C.heading,
          fontWeight: 900,
          fontSize: '1.05rem',
          textTransform: 'none',
        }}
      >
        <span>🆕 {title}</span>
        <span>{open ? '▲ hide' : '▼ show'}</span>
      </Button>
      {open && (
        <Box sx={{ px: 2, pb: 2 }}>
          <Typography sx={{ mb: 1.25, fontSize: '1.02rem' }}>
            {rich(lesson.text)}
          </Typography>
          <Box
            component="pre"
            sx={{
              m: 0,
              p: 1.5,
              borderRadius: '12px',
              bgcolor: C.codeBg,
              color: C.codeText,
              fontFamily: CODE_FONT,
              fontSize: '1rem',
              lineHeight: LINE_HEIGHT,
              overflowX: 'auto',
            }}
          >
            {lesson.code}
          </Box>
        </Box>
      )}
    </Box>
  );
}

// ─── Level screen ────────────────────────────────────────────────────────────

/** What finishing this level earned, shown in a pop-up. */
interface Award {
  /** The world's badge, earned just now (or turned gold just now). */
  badge?: World;
  gold?: boolean;
  /** Every level is now done. */
  master?: boolean;
}

type Outcome =
  | {
      kind: 'win';
      stars: 1 | 2 | 3;
      lines: number;
      cheer: string;
      award?: Award;
    }
  | { kind: 'bump'; what: 'rock' | 'edge'; line: number }
  | { kind: 'hungry'; left: number }
  | { kind: 'needs'; message: string }
  | { kind: 'error'; line: number; message: string };

function LevelScreen({
  index,
  progress,
  onProgress,
  onNext,
}: {
  index: number;
  progress: Progress;
  onProgress: (id: string, update: { stars?: number; code?: string }) => void;
  onNext: () => void;
}) {
  const level: Level = LEVELS[index];
  const world = WORLDS.find(w => w.id === level.world)!;
  const initialCode = progress[level.id]?.code ?? level.starter ?? '';

  const [code, setCode] = useState(initialCode);
  // Start at the end of the last line of code, so the first tapped command
  // follows on from it (inside the loop, for the loop levels' starters). A
  // starter ending in a new line (after a trick) starts on that new line.
  const startCaret = initialCode.endsWith('\n')
    ? initialCode.length
    : initialCode.trimEnd().length;
  const caretRef = useRef(startCaret);
  const [cursorLine, setCursorLine] = useState(() =>
    caretLine(initialCode, startCaret)
  );
  const pendingCaret = useRef<number | null>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const undoStack = useRef<string[]>([]);

  const [frames, setFrames] = useState<Frame[]>([]);
  const [frameIndex, setFrameIndex] = useState(-1);
  const [running, setRunning] = useState(false);
  const [fast, setFast] = useState(false);
  const [outcome, setOutcome] = useState<Outcome | null>(null);
  const [showHint, setShowHint] = useState(false);
  const pendingOutcome = useRef<Outcome | null>(null);
  const [tries, setTries] = useState(0);
  const [award, setAward] = useState<Award | null>(null);
  // Read by the run timer, which shouldn't restart when these change.
  const bestRef = useRef(0);
  bestRef.current = progress[level.id]?.stars ?? 0;
  const codeRef = useRef(code);
  codeRef.current = code;

  const stepMs = fast ? STEP_MS.fast : STEP_MS.normal;
  const frame = frameIndex >= 0 ? frames[frameIndex] : null;
  const trail = useMemo(
    () => new Set(frames.slice(0, frameIndex + 1).map(f => `${f.x},${f.y}`)),
    [frames, frameIndex]
  );

  // Keep the caret where an edit button left it.
  useLayoutEffect(() => {
    const p = pendingCaret.current;
    if (p === null) return;
    pendingCaret.current = null;
    textareaRef.current?.setSelectionRange(p, p);
  }, [code]);

  // Remember the code for this level as Lucas writes it.
  useEffect(() => {
    const t = window.setTimeout(() => onProgress(level.id, { code }), 400);
    return () => window.clearTimeout(t);
  }, [code, level.id, onProgress]);

  const clearRun = () => {
    setRunning(false);
    setFrames([]);
    setFrameIndex(-1);
    setOutcome(null);
    pendingOutcome.current = null;
  };

  const applyCode = (next: string, caret: number, remember = true) => {
    if (next === code) return;
    if (remember) undoStack.current = [...undoStack.current.slice(-99), code];
    caretRef.current = caret;
    setCursorLine(caretLine(next, caret));
    setCode(next);
    if (outcome || frames.length) clearRun();
  };

  const applyEdit = (edit: Edit | null) => {
    if (!edit) return;
    pendingCaret.current = edit.caret;
    applyCode(edit.code, edit.caret);
  };

  const onCaret = useCallback(
    (caret: number) => {
      caretRef.current = caret;
      setCursorLine(caretLine(code, caret));
    },
    [code]
  );

  const undo = () => {
    const prev = undoStack.current.pop();
    if (prev === undefined) return;
    pendingCaret.current = prev.length;
    applyCode(prev, prev.length, false);
  };

  // Play the frames one by one; the result shows when the last one lands.
  useEffect(() => {
    if (!running) return;
    if (frameIndex >= frames.length - 1) {
      const t = window.setTimeout(
        () => {
          const result = pendingOutcome.current;
          setRunning(false);
          setOutcome(result);
          if (result?.kind === 'win' && result.award) setAward(result.award);
          if (result?.kind === 'win' && result.stars > bestRef.current) {
            onProgress(level.id, {
              stars: result.stars,
              code: codeRef.current,
            });
          }
        },
        frames.length ? stepMs : 0
      );
      return () => window.clearTimeout(t);
    }
    const t = window.setTimeout(() => setFrameIndex(i => i + 1), stepMs);
    return () => window.clearTimeout(t);
  }, [running, frameIndex, frames.length, stepMs, level.id, onProgress]);

  const run = () => {
    const compiled = compile(code);
    if (!compiled.ok) {
      clearRun();
      setOutcome({ kind: 'error', ...compiled.error });
      return;
    }
    const sim = simulate(level.map, compiled.program);
    let result: Outcome;
    const usesIdea =
      !level.mustUse ||
      new RegExp(level.mustUse.pattern, 'im').test(codeWithoutComments(code));
    if (sim.solved && !usesIdea) {
      result = { kind: 'needs', message: level.mustUse!.message };
    } else if (sim.solved) {
      const lines = countCodeLines(code);
      const stars = starsFor(lines, level.target);
      // Progress as it will be after this win, to spot new badges.
      const after: Progress = {
        ...progress,
        [level.id]: { ...progress[level.id], stars: Math.max(stars, best) },
      };
      const award: Award = {};
      if (worldDone(after, level.world) && !worldDone(progress, level.world)) {
        award.badge = world;
      }
      if (worldGold(after, level.world) && !worldGold(progress, level.world)) {
        award.badge = world;
        award.gold = true;
      }
      if (allDone(after) && !allDone(progress)) award.master = true;
      result = {
        kind: 'win',
        stars,
        lines,
        cheer: cheerFor(stars, playerName()),
        award: award.badge || award.master ? award : undefined,
      };
    } else if (sim.error) {
      result = { kind: 'error', ...sim.error };
    } else if (sim.bump) {
      result = { kind: 'bump', what: sim.bump.kind, line: sim.bump.line };
    } else {
      result = { kind: 'hungry', left: sim.bananasLeft };
    }
    if (result.kind !== 'win') setTries(t => t + 1);
    pendingOutcome.current = result;
    setOutcome(null);
    setFrames(sim.frames);
    setFrameIndex(-1);
    setRunning(true);
  };

  // Whether the number buttons have a line to change (checked at the end of
  // the cursor's line, so it updates as the cursor moves).
  const cursorLineEnd = code.split('\n').slice(0, cursorLine).join('\n').length;
  const numberLine = setNumberNear(code, cursorLineEnd, 1) !== null;
  const best = progress[level.id]?.stars ?? 0;
  const hasNext = index < LEVELS.length - 1;
  const nextWorld =
    hasNext && LEVELS[index + 1].world !== level.world
      ? WORLDS.find(w => w.id === LEVELS[index + 1].world)
      : undefined;
  const firstOfWorld = LEVELS.findIndex(l => l.world === level.world) === index;
  const tricks = world.commands.includes('trick') ? definedTricks(code) : [];

  const tapCommand = (c: Command) => {
    if (c === 'else') return applyEdit(insertElse(code, caretRef.current));
    const text =
      c === 'trick' ? `${freshTrickName(code)} = ->` : COMMAND_BUTTONS[c].code;
    applyEdit(insertCommand(code, caretRef.current, text));
  };

  // After this level: how far through the world and the whole game.
  const solvedAfter = LEVELS.filter(
    l => l.id === level.id || !!progress[l.id]?.stars
  ).length;
  const worldLeft = levelsOf(level.world).filter(
    l => l.id !== level.id && !progress[l.id]?.stars
  ).length;
  const progressLine =
    `✅ ${solvedAfter} of ${LEVELS.length} levels done` +
    (worldLeft > 0
      ? ` · ${worldLeft} more to earn the ${world.badge.emoji} ${world.badge.name} badge!`
      : '');
  const keepGoing =
    tries > 0 && outcome && outcome.kind !== 'win'
      ? KEEP_GOING[(tries - 1) % KEEP_GOING.length]
      : null;

  const outcomeView = outcome && (
    <Box
      role="status"
      sx={{
        p: 2,
        borderRadius: '14px',
        textAlign: 'center',
        bgcolor:
          outcome.kind === 'win'
            ? withAlpha(palette.green425, 0.25)
            : withAlpha(palette.orange450, 0.18),
        border: `2px solid ${outcome.kind === 'win' ? palette.green350 : palette.orange450}`,
        color: C.text,
      }}
    >
      {outcome.kind === 'win' ? (
        <>
          <Typography sx={{ fontWeight: 900, fontSize: '1.4rem' }}>
            {outcome.cheer}
          </Typography>
          <Stars n={outcome.stars} size="1.8rem" />
          <Typography sx={{ mt: 0.5 }}>
            {outcome.stars === 3
              ? `Perfect — just ${outcome.lines} line${outcome.lines === 1 ? '' : 's'} of code!`
              : `You used ${outcome.lines} lines. Can you do it in ${level.target} for ⭐⭐⭐?`}
          </Typography>
          <Typography sx={{ mt: 0.75, color: C.muted, fontSize: '0.95rem' }}>
            {progressLine}
          </Typography>
          {nextWorld && (
            <Typography sx={{ mt: 1, fontWeight: 800 }}>
              🏅 World {level.world} complete! Next up: {nextWorld.emoji} World{' '}
              {nextWorld.id} — {nextWorld.title}
            </Typography>
          )}
          {hasNext && (
            <Button
              onClick={onNext}
              variant="contained"
              sx={{
                mt: 1.5,
                ...chipSx(palette.green575),
                fontFamily: 'inherit',
                px: 3,
              }}
            >
              {nextWorld ? `Start World ${nextWorld.id} ▶` : 'Next level ▶'}
            </Button>
          )}
          {!hasNext && (
            <Typography sx={{ mt: 1, fontWeight: 800 }}>
              🏆 You finished every level — you’re a Code Master!
            </Typography>
          )}
        </>
      ) : outcome.kind === 'bump' ? (
        <Typography sx={{ fontWeight: 800, fontSize: '1.1rem' }}>
          {outcome.what === 'rock'
            ? `💥 Bonk! The monkey walked into a rock on line ${outcome.line}.`
            : `🌊 Whoa! The monkey nearly fell in the water on line ${outcome.line}.`}{' '}
          Fix your code and try again!
        </Typography>
      ) : outcome.kind === 'needs' ? (
        <Typography sx={{ fontWeight: 800, fontSize: '1.1rem' }}>
          🍌 You got the bananas — nice! {outcome.message}
        </Typography>
      ) : outcome.kind === 'hungry' ? (
        <Typography sx={{ fontWeight: 800, fontSize: '1.1rem' }}>
          🍌 The monkey is still hungry — {outcome.left} banana
          {outcome.left === 1 ? '' : 's'} left. Add more code!
        </Typography>
      ) : (
        <Typography sx={{ fontWeight: 800, fontSize: '1.05rem' }}>
          🤔 Line {outcome.line}: {outcome.message}
        </Typography>
      )}
      {keepGoing && (
        <Typography sx={{ mt: 0.75, color: C.muted }}>
          {keepGoing}
          {tries >= 3 &&
            !showHint &&
            ' Tap “Need a hint?” at the top for help.'}
        </Typography>
      )}
    </Box>
  );

  return (
    <Box>
      <Box
        sx={{
          mb: 2,
          p: 2,
          borderRadius: '16px',
          bgcolor: C.panel,
          border: `1px solid ${C.border}`,
          color: C.text,
        }}
      >
        <Box
          sx={{
            display: 'flex',
            alignItems: 'center',
            gap: 1,
            flexWrap: 'wrap',
            mb: 0.5,
          }}
        >
          <Typography
            sx={{
              color: C.heading,
              fontWeight: 900,
              fontSize: '1.2rem',
              flex: 1,
            }}
          >
            {world.emoji} {level.id} · {level.title}
          </Typography>
          {best > 0 && <Stars n={best} />}
        </Box>
        <Typography sx={{ fontSize: '1.02rem' }}>
          {rich(level.intro)}
        </Typography>
        <Typography sx={{ mt: 0.75, color: C.muted, fontSize: '0.9rem' }}>
          ⭐⭐⭐ in {level.target} line{level.target === 1 ? '' : 's'} of code
          {' · '}
          {showHint ? (
            <Box component="span" sx={{ color: C.text }}>
              💡 {rich(level.hint)}
            </Box>
          ) : (
            <Button
              size="small"
              onClick={() => setShowHint(true)}
              sx={{
                p: 0,
                minWidth: 0,
                color: C.heading,
                textTransform: 'none',
                fontWeight: 700,
                verticalAlign: 'baseline',
              }}
            >
              Need a hint? 💡
            </Button>
          )}
        </Typography>
      </Box>

      {world.lesson && (
        <LessonBox
          lesson={world.lesson}
          title={`New idea: ${world.title} ${world.emoji}`}
          startOpen={firstOfWorld && !best}
        />
      )}

      <Box
        sx={{
          display: 'grid',
          gridTemplateColumns: { xs: '1fr', md: '1.1fr 1fr' },
          gap: 2,
          alignItems: 'start',
        }}
      >
        <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5 }}>
          <Board
            map={level.map}
            frame={frame}
            trail={trail}
            stepMs={stepMs}
            celebrate={outcome?.kind === 'win'}
          />
          {outcomeView}
        </Box>

        <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.25 }}>
          <CodeEditor
            code={code}
            onChange={(next, caret) => applyCode(next, caret)}
            onCaret={onCaret}
            textareaRef={textareaRef}
            activeLine={running ? frame?.line : undefined}
            errorLine={
              outcome?.kind === 'error' || outcome?.kind === 'bump'
                ? outcome.line
                : undefined
            }
            readOnly={running}
          />

          {/* Commands for this world */}
          <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
            {world.commands.map(c => (
              <Button
                key={c}
                disabled={running}
                onClick={() => tapCommand(c)}
                sx={chipSx(COMMAND_BUTTONS[c].color)}
              >
                {COMMAND_BUTTONS[c].label}
              </Button>
            ))}
            {tricks.map(t => (
              <Button
                key={`call-${t}`}
                disabled={running}
                aria-label={`Use the ${t} trick`}
                onClick={() =>
                  applyEdit(insertCommand(code, caretRef.current, `${t}()`))
                }
                sx={chipSx(palette.magenta650)}
              >
                📣 {t}()
              </Button>
            ))}
          </Box>

          {/* Change the number on the current line */}
          <Box
            sx={{
              display: 'flex',
              gap: 0.75,
              flexWrap: 'wrap',
              alignItems: 'center',
            }}
          >
            <Typography sx={{ color: C.muted, fontSize: '0.85rem', mr: 0.5 }}>
              Number:
            </Typography>
            {[
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              ...(world.tens ? [10, 20, 30, 40] : []),
            ].map(n => (
              <Button
                key={n}
                disabled={running || !numberLine}
                aria-label={`Set number to ${n}`}
                onClick={() =>
                  applyEdit(setNumberNear(code, caretRef.current, n))
                }
                sx={{ ...chipSx(palette.amber950), minHeight: 40, px: 1.2 }}
              >
                {n}
              </Button>
            ))}
          </Box>

          {/* Line tools */}
          <Box sx={{ display: 'flex', gap: 0.75, flexWrap: 'wrap' }}>
            <Button
              disabled={running}
              onClick={() => applyEdit(indentLine(code, caretRef.current, 1))}
              aria-label="Push the line in (into a loop)"
              sx={chipSx(palette.slate775)}
            >
              ⇥ in
            </Button>
            <Button
              disabled={running}
              onClick={() => applyEdit(indentLine(code, caretRef.current, -1))}
              aria-label="Move the line out (out of a loop)"
              sx={chipSx(palette.slate775)}
            >
              ⇤ out
            </Button>
            <Button
              disabled={running || !code}
              onClick={() => applyEdit(deleteLine(code, caretRef.current))}
              aria-label="Delete this line"
              sx={chipSx(palette.slate775)}
            >
              ✖ line
            </Button>
            <Button
              disabled={running || !undoStack.current.length}
              onClick={undo}
              aria-label="Undo"
              sx={chipSx(palette.slate775)}
            >
              ↶ undo
            </Button>
          </Box>

          {/* Run controls */}
          <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
            {running ? (
              <Button
                onClick={clearRun}
                sx={{ ...chipSx(palette.red425), flex: 1, fontSize: '1.15rem' }}
              >
                ■ Stop
              </Button>
            ) : (
              <Button
                onClick={run}
                sx={{
                  ...chipSx(palette.green575),
                  flex: 1,
                  fontSize: '1.15rem',
                }}
              >
                ▶ Run
              </Button>
            )}
            <Button
              disabled={running || frameIndex < 0}
              onClick={clearRun}
              aria-label="Put the monkey back at the start"
              sx={chipSx(palette.teal800)}
            >
              ↺ Reset
            </Button>
            <Button
              onClick={() => setFast(f => !f)}
              aria-pressed={fast}
              sx={chipSx(fast ? palette.amber950 : palette.slate775)}
            >
              {fast ? '🐇 fast' : '🐢 normal'}
            </Button>
          </Box>
        </Box>
      </Box>
      {outcome?.kind === 'win' && (
        <Confetti key={outcome.cheer + outcome.lines} />
      )}
      {award && (
        <AwardDialog
          award={award}
          onClose={() => setAward(null)}
          onNext={
            hasNext
              ? () => {
                  setAward(null);
                  onNext();
                }
              : undefined
          }
        />
      )}
    </Box>
  );
}

// ─── Page ────────────────────────────────────────────────────────────────────

function CodeMonkeySection() {
  const navigate = useNavigate();
  const [progress, setProgress] = useState<Progress>(loadProgress);
  const [levelIndex, setLevelIndex] = useState<number | null>(null);

  const onProgress = useCallback(
    (id: string, update: { stars?: number; code?: string }) =>
      setProgress(prev => {
        const next = { ...prev, [id]: { ...prev[id], ...update } };
        saveProgress(next);
        return next;
      }),
    []
  );

  const topRef = useRef<HTMLDivElement>(null);
  const open = (i: number | null) => {
    setLevelIndex(i);
    topRef.current?.scrollIntoView();
  };

  return (
    <Box
      sx={{
        minHeight: '100dvh',
        background: C.pageBg,
        px: { xs: 1.5, sm: 3 },
        py: 2,
      }}
    >
      <Box ref={topRef} sx={{ maxWidth: 1200, mx: 'auto' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, mb: 2 }}>
          <IconButton
            onClick={() =>
              levelIndex === null ? navigate({ to: '/' }) : open(null)
            }
            aria-label={levelIndex === null ? 'Back to home' : 'Back to levels'}
            sx={{
              color: C.text,
              bgcolor: withAlpha(palette.white, 0.08),
              border: `1px solid ${C.border}`,
              borderRadius: '12px',
              '&:hover': { bgcolor: withAlpha(palette.white, 0.15) },
            }}
          >
            <ArrowBackIcon />
          </IconButton>
          <Typography
            variant="h5"
            noWrap
            sx={{ flex: 1, minWidth: 0, fontWeight: 900, color: C.heading }}
          >
            🐵 Code Monkey
          </Typography>
          <Typography sx={{ color: C.text, fontWeight: 800 }}>
            ⭐ {totalStars(progress)} / {LEVELS.length * 3}
          </Typography>
        </Box>

        {levelIndex === null ? (
          <LevelSelect progress={progress} onOpen={open} />
        ) : (
          <LevelScreen
            key={LEVELS[levelIndex].id}
            index={levelIndex}
            progress={progress}
            onProgress={onProgress}
            onNext={() => open(levelIndex + 1)}
          />
        )}
      </Box>
    </Box>
  );
}

export default CodeMonkeySection;
