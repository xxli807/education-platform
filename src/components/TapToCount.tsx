import { palette, withAlpha } from '../theme/palette';
import { Box } from '@mui/material';
import { useTapCount } from '../utils/useTapCount';

/** Rows of pictures to touch and count. Remount (key) for each question. */
function TapToCount({
  emoji,
  rows,
  plus = false,
  muted,
  locked,
}: {
  emoji: string;
  rows: number[];
  /** show a plus sign between the rows */
  plus?: boolean;
  muted: boolean;
  /** once answered, touching no longer counts */
  locked: boolean;
}) {
  const { tap, numberOf } = useTapCount(muted, locked);
  return (
    <Box>
      {rows.map((n, r) => {
        const before = rows.slice(0, r).reduce((a, b) => a + b, 0);
        return (
          <Box key={r}>
            {plus && r > 0 && (
              <Box aria-hidden sx={{ fontSize: '1.4rem', lineHeight: 1.3 }}>
                ➕
              </Box>
            )}
            <Box
              sx={{
                display: 'flex',
                flexWrap: 'wrap',
                justifyContent: 'center',
              }}
            >
              {Array.from({ length: n }, (_, k) => {
                const i = before + k;
                const number = numberOf(i);
                return (
                  <Box
                    key={i}
                    component="button"
                    type="button"
                    aria-label={number ? `Counted ${number}` : 'Count this one'}
                    onClick={() => tap(i)}
                    sx={{
                      position: 'relative',
                      width: { xs: 40, sm: 46 },
                      height: { xs: 38, sm: 42 },
                      p: 0,
                      border: 0,
                      borderRadius: '12px',
                      cursor: locked ? 'default' : 'pointer',
                      touchAction: 'manipulation',
                      fontSize: { xs: '1.6rem', sm: '1.9rem' },
                      lineHeight: 1,
                      bgcolor: number
                        ? withAlpha(palette.green400, 0.35)
                        : 'transparent',
                      '&:focus-visible': {
                        outline: `3px solid ${palette.purple675}`,
                      },
                    }}
                  >
                    <span aria-hidden>{emoji}</span>
                    {number > 0 && <CountBadge n={number} />}
                  </Box>
                );
              })}
            </Box>
          </Box>
        );
      })}
    </Box>
  );
}

export function CountBadge({ n }: { n: number }) {
  return (
    <Box
      aria-hidden
      sx={{
        position: 'absolute',
        right: 0,
        bottom: 0,
        width: 22,
        height: 22,
        borderRadius: '50%',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        bgcolor: palette.purple625,
        color: palette.white,
        border: `2px solid ${palette.white}`,
        fontSize: '0.75rem',
        fontWeight: 900,
        animation: 'pop 0.25s ease both',
      }}
    >
      {n}
    </Box>
  );
}

export default TapToCount;
