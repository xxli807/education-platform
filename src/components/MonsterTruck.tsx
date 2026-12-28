import { palette, withAlpha } from '../theme/palette';
import { Box, Button } from '@mui/material';
import { useEffect, useRef, useState } from 'react';
import { speak } from '../utils/speak';

/** a different truck for each level */
const TRUCKS = [
  { body: palette.red425, trim: palette.amber450 },
  { body: palette.blue675, trim: palette.green400 },
  { body: palette.purple425, trim: palette.orange325 },
];

const truckFor = (level: number) => TRUCKS[(level - 1) % TRUCKS.length];

function Wheel({ x, rolling }: { x: number; rolling: boolean }) {
  return (
    <g transform={`translate(${x} 82)`}>
      <g
        style={{
          animation: rolling ? 'truckWheel 0.5s linear infinite' : 'none',
        }}
      >
        <circle r="26" fill={palette.slate950} />
        {/* chunky tread */}
        <circle
          r="25"
          fill="none"
          stroke={palette.slate575}
          strokeWidth="5"
          strokeDasharray="6 7"
        />
        <circle r="13" fill={palette.slate200} />
        <path
          d="M-12 0 H12 M0 -12 V12"
          stroke={palette.slate575}
          strokeWidth="4"
        />
      </g>
    </g>
  );
}

function MonsterTruck({
  level,
  rolling = false,
}: {
  level: number;
  rolling?: boolean;
}) {
  const { body, trim } = truckFor(level);
  return (
    <svg
      viewBox="0 0 170 110"
      aria-hidden
      style={{ width: '100%', display: 'block', overflow: 'visible' }}
    >
      {/* suspension */}
      <path
        d="M40 82 L62 56 M130 82 L108 56 M40 82 H130"
        stroke={palette.slate575}
        strokeWidth="6"
        strokeLinecap="round"
      />
      {/* cab, window, body */}
      <path d="M58 32 L70 8 H108 L122 32Z" fill={body} />
      <path
        d="M68 30 L76 14 H92 V30Z M97 30 V14 H105 L114 30Z"
        fill={palette.cyan200}
      />
      <path
        d="M10 32 H150 Q162 34 162 46 V56 H8 V38 Q8 32 10 32Z"
        fill={body}
      />
      {/* flames down the side */}
      <path
        d="M160 54 H60 L84 48 L66 42 L104 44 L92 36 L134 40 Q156 42 160 54Z"
        fill={trim}
      />
      {/* friendly face: headlight eye and a toothy grin */}
      <circle cx="152" cy="42" r="7" fill={palette.white} />
      <circle cx="154" cy="42" r="3.4" fill={palette.slate950} />
      <path
        d="M136 56 L141 64 L146 56 L151 64 L156 56 L160 62 V56Z"
        fill={palette.white}
      />
      {/* exhaust */}
      <path
        d="M22 32 V14"
        stroke={palette.slate400}
        strokeWidth="6"
        strokeLinecap="round"
      />
      <Wheel x={40} rolling={rolling} />
      <Wheel x={130} rolling={rolling} />
    </svg>
  );
}

/** Progress bar: the truck drives towards the flag, and jumps when he's right. */
export function TruckRoad({
  done,
  total,
  level,
  jump,
  turbo,
}: {
  done: number;
  total: number;
  level: number;
  /** true while a right answer is being celebrated */
  jump: boolean;
  /** three or more right in a row: flames out the back */
  turbo: boolean;
}) {
  return (
    <Box
      role="progressbar"
      aria-label="Rounds finished"
      aria-valuemin={0}
      aria-valuemax={total}
      aria-valuenow={done}
      sx={{ position: 'relative', height: 58 }}
    >
      <TruckStyles />
      <Box
        aria-hidden
        sx={{
          position: 'absolute',
          left: 0,
          right: 0,
          bottom: 0,
          height: 16,
          borderRadius: 999,
          bgcolor: palette.slate575,
          backgroundImage: `repeating-linear-gradient(90deg, ${palette.amber200} 0 14px, transparent 14px 30px)`,
          backgroundSize: '100% 3px',
          backgroundPosition: '0 50%',
          backgroundRepeat: 'no-repeat',
        }}
      />
      <Box
        aria-hidden
        sx={{ position: 'absolute', right: 0, bottom: 8, fontSize: '1.8rem' }}
      >
        🏁
      </Box>
      <Box
        aria-hidden
        sx={{
          position: 'absolute',
          bottom: 6,
          width: 70,
          left: `calc((100% - 96px) * ${done / total})`,
          transition: 'left 0.8s cubic-bezier(0.3, 0, 0.3, 1)',
        }}
      >
        <Box
          key={String(jump)}
          sx={{
            position: 'relative',
            animation: jump ? 'truckHop 0.7s ease both' : 'none',
          }}
        >
          {turbo && (
            <Box
              sx={{
                position: 'absolute',
                right: '88%',
                top: 8,
                fontSize: '1.5rem',
                lineHeight: 1,
                transform: 'rotate(-90deg)',
              }}
            >
              🔥
            </Box>
          )}
          <MonsterTruck level={level} rolling={jump} />
        </Box>
      </Box>
    </Box>
  );
}

const SHOW_MS = 3200;
const CARS = [
  palette.teal375,
  palette.amber525,
  palette.pink325,
  palette.cyan400,
];

/** The prize after ten rounds: tap GO to make the truck jump and crush cars. */
export function TruckShow({ level, muted }: { level: number; muted: boolean }) {
  const [run, setRun] = useState(0);
  const [driving, setDriving] = useState(false);
  const timer = useRef<number | undefined>(undefined);
  const audio = useRef<AudioContext | null>(null);
  // each level gets a bigger trick: jump, back flip, fire flip
  const trick = (level - 1) % 3;

  useEffect(() => {
    if (!muted) speak('You won a monster truck show! Tap go!');
  }, [muted]);
  useEffect(
    () => () => {
      window.clearTimeout(timer.current);
      void audio.current?.close();
    },
    []
  );

  const go = () => {
    if (driving) return;
    setRun(r => r + 1);
    setDriving(true);
    if (!muted) {
      audio.current ??= startAudio();
      if (audio.current) engineSound(audio.current);
    }
    timer.current = window.setTimeout(() => setDriving(false), SHOW_MS);
  };

  const move = (name: string, extra = 'ease-in-out') =>
    driving ? `${name} ${SHOW_MS}ms ${extra} both` : 'none';

  return (
    <Box
      sx={{
        // sizes below are in cqw, so the show fits any screen
        containerType: 'inline-size',
        maxWidth: 760,
        mx: 'auto',
        my: 2,
      }}
    >
      <TruckStyles />
      <Box
        sx={{
          position: 'relative',
          height: '52cqw',
          overflow: 'hidden',
          borderRadius: '28px',
          border: `5px solid ${palette.white}`,
          boxShadow: `0 12px 30px ${withAlpha(palette.black, 0.18)}`,
          background: `linear-gradient(180deg, ${palette.indigo475} 0%, ${palette.purple425} 45%, ${palette.orange325} 78%)`,
        }}
      >
        {/* cheering crowd */}
        <Box
          key={`crowd-${run}`}
          aria-hidden
          sx={{
            position: 'absolute',
            left: 0,
            right: 0,
            bottom: '15cqw',
            textAlign: 'center',
            whiteSpace: 'nowrap',
            fontSize: '4.6cqw',
            letterSpacing: '1.4cqw',
            animation: driving ? 'crowdJump 0.45s ease infinite' : 'none',
          }}
        >
          🐻🐸🐰🦁🐼🐯🐵🐶🐱🐨🐷🐮
        </Box>
        {/* dirt */}
        <Box
          aria-hidden
          sx={{
            position: 'absolute',
            left: 0,
            right: 0,
            bottom: 0,
            height: '12cqw',
            background: `linear-gradient(180deg, ${palette.brown400}, ${palette.brown650})`,
          }}
        />
        {/* ramp */}
        <Box
          component="svg"
          viewBox="0 0 100 50"
          aria-hidden
          sx={{
            position: 'absolute',
            left: '27cqw',
            bottom: '10cqw',
            width: '16cqw',
          }}
        >
          <path d="M0 50 Q60 46 96 4 V50Z" fill={palette.amber625} />
          <path
            d="M4 48 Q60 44 94 6"
            stroke={palette.white}
            strokeWidth="5"
            strokeDasharray="9 7"
            fill="none"
          />
        </Box>
        {/* cars waiting to be crushed */}
        {CARS.map((color, i) => (
          <Box
            key={`${color}-${run}`}
            component="svg"
            viewBox="0 0 100 50"
            aria-hidden
            sx={{
              position: 'absolute',
              left: `${47 + i * 10}cqw`,
              bottom: '9.5cqw',
              width: '10cqw',
              transformOrigin: '50% 100%',
              animation: driving
                ? `carSquash 0.3s ease ${SHOW_MS * (0.66 + i * 0.035)}ms forwards`
                : 'none',
            }}
          >
            <path d="M24 22 L34 5 H66 L78 22Z" fill={palette.cyan25} />
            <path
              d="M4 40 V26 Q5 20 14 20 H86 Q96 21 96 30 V40Z"
              fill={color}
            />
            <circle cx="24" cy="41" r="8" fill={palette.slate950} />
            <circle cx="76" cy="41" r="8" fill={palette.slate950} />
          </Box>
        ))}
        {/* crunch! */}
        {driving &&
          ['💥', '💨', '⭐', '💥', '⭐'].map((e, i) => (
            <Box
              key={`${run}-${i}`}
              aria-hidden
              sx={{
                position: 'absolute',
                left: `${48 + i * 8}cqw`,
                bottom: '16cqw',
                fontSize: '7cqw',
                animation: `crunch 0.8s ease ${SHOW_MS * 0.67 + i * 90}ms both`,
              }}
            >
              {e}
            </Box>
          ))}
        {/* the truck */}
        <Box
          key={`truck-${run}`}
          aria-hidden
          sx={{
            position: 'absolute',
            left: 0,
            bottom: '8cqw',
            width: '23cqw',
            transform: 'translateX(2cqw)',
            animation: move('truckAcross', 'linear'),
          }}
        >
          <Box sx={{ animation: move(`truckTrick${trick}`) }}>
            <Box
              sx={{
                animation: driving ? 'none' : 'truckRev 0.25s linear infinite',
              }}
            >
              {trick === 2 && driving && (
                <Box
                  sx={{
                    position: 'absolute',
                    right: '92%',
                    top: '18%',
                    fontSize: '7cqw',
                    transform: 'rotate(-90deg)',
                  }}
                >
                  🔥
                </Box>
              )}
              <MonsterTruck level={level} rolling={driving} />
            </Box>
          </Box>
        </Box>
        {!driving && (
          <Button
            onClick={go}
            aria-label={run ? 'Go again' : 'Go'}
            sx={{
              position: 'absolute',
              top: '5cqw',
              left: '50%',
              transform: 'translateX(-50%)',
              minWidth: 150,
              minHeight: 64,
              borderRadius: '999px',
              fontWeight: 900,
              fontSize: '1.7rem',
              color: palette.white,
              bgcolor: palette.green550,
              border: `4px solid ${palette.white}`,
              boxShadow: `0 6px 0 ${palette.green850}`,
              '&:hover': { bgcolor: palette.green575 },
            }}
          >
            {run ? 'AGAIN! 🔁' : 'GO! 🚦'}
          </Button>
        )}
      </Box>
    </Box>
  );
}

function TruckStyles() {
  return (
    <style>{`
      @keyframes truckWheel { to { transform: rotate(360deg); } }
      @keyframes truckRev { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-2px); } }
      @keyframes truckHop {
        0% { transform: translateY(0); }
        35% { transform: translateY(-24px) rotate(-16deg); }
        75% { transform: translateY(0) rotate(5deg); }
        100% { transform: translateY(0); }
      }
      @keyframes truckAcross {
        0% { transform: translateX(2cqw); }
        12% { transform: translateX(0cqw); }
        35% { transform: translateX(20cqw); }
        43% { transform: translateX(30cqw); }
        66% { transform: translateX(47cqw); }
        100% { transform: translateX(112cqw); }
      }
      @keyframes truckTrick0 {
        0%, 30% { transform: translateY(0) rotate(0); }
        43% { transform: translateY(-9cqw) rotate(-24deg); }
        54% { transform: translateY(-19cqw) rotate(-4deg); }
        66% { transform: translateY(-1cqw) rotate(8deg); }
        72% { transform: translateY(-4cqw) rotate(-3deg); }
        79%, 100% { transform: translateY(0) rotate(0); }
      }
      @keyframes truckTrick1 {
        0%, 30% { transform: translateY(0) rotate(0); }
        43% { transform: translateY(-9cqw) rotate(-24deg); }
        54% { transform: translateY(-23cqw) rotate(-200deg); }
        66% { transform: translateY(-1cqw) rotate(-352deg); }
        72% { transform: translateY(-4cqw) rotate(-363deg); }
        79%, 100% { transform: translateY(0) rotate(-360deg); }
      }
      @keyframes truckTrick2 {
        0%, 30% { transform: translateY(0) rotate(0); }
        43% { transform: translateY(-9cqw) rotate(-24deg); }
        54% { transform: translateY(-25cqw) rotate(-380deg); }
        66% { transform: translateY(-1cqw) rotate(-712deg); }
        72% { transform: translateY(-4cqw) rotate(-723deg); }
        79%, 100% { transform: translateY(0) rotate(-720deg); }
      }
      @keyframes carSquash { to { transform: scale(1.08, 0.32); } }
      @keyframes crunch {
        0% { transform: translateY(2cqw) scale(0); opacity: 0; }
        30% { transform: translateY(-2cqw) scale(1.2); opacity: 1; }
        100% { transform: translateY(-12cqw) scale(0.8); opacity: 0; }
      }
      @keyframes crowdJump { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-1.4cqw); } }
    `}</style>
  );
}

// ─── Sound (Web Audio, no files) ──────────────────────────────────────────────
function startAudio(): AudioContext | null {
  try {
    return new AudioContext();
  } catch {
    return null;
  }
}

/** engine revving up, then a thump when the truck lands */
function engineSound(ctx: AudioContext) {
  const t = ctx.currentTime;
  const land = t + (SHOW_MS / 1000) * 0.66;
  const engine = ctx.createOscillator();
  const volume = ctx.createGain();
  engine.type = 'sawtooth';
  engine.frequency.setValueAtTime(55, t);
  engine.frequency.linearRampToValueAtTime(150, t + 1.4);
  engine.frequency.linearRampToValueAtTime(80, land);
  engine.frequency.linearRampToValueAtTime(130, t + SHOW_MS / 1000);
  volume.gain.setValueAtTime(0.0001, t);
  volume.gain.exponentialRampToValueAtTime(0.06, t + 0.2);
  volume.gain.exponentialRampToValueAtTime(0.0001, t + SHOW_MS / 1000);
  engine.connect(volume).connect(ctx.destination);
  engine.start(t);
  engine.stop(t + SHOW_MS / 1000);

  const thump = ctx.createOscillator();
  const thumpVolume = ctx.createGain();
  thump.frequency.setValueAtTime(140, land);
  thump.frequency.exponentialRampToValueAtTime(40, land + 0.3);
  thumpVolume.gain.setValueAtTime(0.35, land);
  thumpVolume.gain.exponentialRampToValueAtTime(0.0001, land + 0.4);
  thump.connect(thumpVolume).connect(ctx.destination);
  thump.start(land);
  thump.stop(land + 0.45);
}
