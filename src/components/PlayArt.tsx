import { palette } from '../theme/palette';
import { Box } from '@mui/material';
import type { ReactNode } from 'react';
import { CountBadge } from './TapToCount';
import { useTapCount } from '../utils/useTapCount';
import type { OptionArt, RoundVisual, ShapeName } from '../data/playTypes';

const HUES = [
  palette.red425,
  palette.blue675,
  palette.green550,
  palette.amber625,
  palette.purple425,
  palette.pink650,
];

const SHAPE_PATHS: Record<ShapeName, ReactNode> = {
  circle: <circle cx="50" cy="50" r="38" />,
  square: <rect x="16" y="16" width="68" height="68" />,
  triangle: <polygon points="50,14 88,80 12,80" />,
  rectangle: <rect x="8" y="29" width="84" height="42" />,
  oval: <ellipse cx="50" cy="50" rx="43" ry="26" />,
  star: (
    <polygon points="50,8 61,38 93,39 68,59 77,90 50,72 23,90 32,59 7,39 39,38" />
  ),
  heart: (
    <path d="M50 88 C20 64 8 48 8 32 A21 21 0 0 1 50 28 A21 21 0 0 1 92 32 C92 48 80 64 50 88Z" />
  ),
};

/** The picture on an answer button. */
export function OptionPicture({ art }: { art: OptionArt }) {
  if (art.kind === 'shape')
    return (
      <Box
        component="svg"
        viewBox="0 0 100 100"
        aria-hidden
        sx={{
          width: { xs: 74, sm: 104 },
          height: { xs: 74, sm: 104 },
          fill: HUES[art.hue],
          transform: `rotate(${art.turn}deg)`,
        }}
      >
        {SHAPE_PATHS[art.shape]}
      </Box>
    );
  if (art.kind === 'strip')
    return (
      <Box
        aria-hidden
        sx={{
          alignSelf: 'flex-start',
          ml: '4%',
          my: { xs: 4, sm: 5 },
          width: `${art.width}%`,
          height: 22,
          borderRadius: '8px',
          bgcolor: HUES[art.hue],
        }}
      />
    );
  if (art.kind === 'size')
    return (
      <Box
        aria-hidden
        sx={{
          height: { xs: 92, sm: 124 },
          display: 'flex',
          alignItems: 'flex-end',
          lineHeight: 1.1,
          fontSize: {
            xs: `${4.4 * art.scale}rem`,
            sm: `${6 * art.scale}rem`,
          },
        }}
      >
        {art.emoji}
      </Box>
    );
  // a single picture is big; a group shrinks and wraps
  const many = [...art.emoji].filter(ch => ch !== '\uFE0F').length > 1;
  return (
    <Box
      aria-hidden
      sx={{
        fontSize: many
          ? { xs: '1.7rem', sm: '2.1rem' }
          : { xs: '3rem', sm: '3.8rem' },
        lineHeight: 1.2,
        maxWidth: { xs: '100%', sm: 210 },
        overflowWrap: 'anywhere',
      }}
    >
      {art.emoji}
    </Box>
  );
}

/** The drawing on a question card. Remount (key) for each question. */
export function RoundPicture({
  visual,
  muted,
  locked,
}: {
  visual: RoundVisual;
  muted: boolean;
  locked: boolean;
}) {
  const { tap, numberOf } = useTapCount(muted, locked);
  if (visual.kind === 'tenFrame')
    return (
      <Box
        role="group"
        aria-label="Ten frame with dots"
        sx={{
          display: 'inline-grid',
          gridTemplateColumns: 'repeat(5, 1fr)',
          border: `4px solid ${palette.purple625}`,
          borderRadius: '10px',
          overflow: 'hidden',
          mb: 1.5,
        }}
      >
        {Array.from({ length: 10 }, (_, i) => (
          <Box
            key={i}
            sx={{
              width: { xs: 50, sm: 72 },
              height: { xs: 50, sm: 72 },
              border: `1px solid ${palette.purple300}`,
              bgcolor: palette.white,
              p: 1,
            }}
          >
            {i < visual.n && (
              <Box
                component="button"
                type="button"
                aria-label={
                  numberOf(i) ? `Counted ${numberOf(i)}` : 'Count this dot'
                }
                onClick={() => tap(i)}
                sx={{
                  position: 'relative',
                  display: 'block',
                  width: '100%',
                  height: '100%',
                  p: 0,
                  border: 0,
                  borderRadius: '50%',
                  cursor: locked ? 'default' : 'pointer',
                  touchAction: 'manipulation',
                  bgcolor: palette.red425,
                  '&:focus-visible': {
                    outline: `3px solid ${palette.purple675}`,
                  },
                }}
              >
                {numberOf(i) > 0 && <CountBadge n={numberOf(i)} />}
              </Box>
            )}
          </Box>
        ))}
      </Box>
    );

  const hand = (deg: number, length: number) => ({
    x2: 100 + length * Math.sin((deg * Math.PI) / 180),
    y2: 100 - length * Math.cos((deg * Math.PI) / 180),
  });
  return (
    <Box
      component="svg"
      viewBox="0 0 200 200"
      role="img"
      aria-label="Clock"
      sx={{ width: { xs: 190, sm: 230 }, display: 'block', mx: 'auto', mb: 1 }}
    >
      <circle
        cx="100"
        cy="100"
        r="94"
        fill={palette.white}
        stroke={palette.purple625}
        strokeWidth="6"
      />
      {Array.from({ length: 12 }, (_, i) => {
        const { x2, y2 } = hand((i + 1) * 30, 76);
        return (
          <text
            key={i}
            x={x2}
            y={y2}
            textAnchor="middle"
            dominantBaseline="central"
            fontSize="19"
            fontWeight="800"
            fill={palette.slate950}
          >
            {i + 1}
          </text>
        );
      })}
      <line
        x1="100"
        y1="100"
        {...hand(visual.half ? 180 : 0, 64)}
        stroke={palette.blue675}
        strokeWidth="6"
        strokeLinecap="round"
      />
      <line
        x1="100"
        y1="100"
        {...hand((visual.hour + (visual.half ? 0.5 : 0)) * 30, 40)}
        stroke={palette.red550}
        strokeWidth="9"
        strokeLinecap="round"
      />
      <circle cx="100" cy="100" r="7" fill={palette.slate950} />
    </Box>
  );
}
