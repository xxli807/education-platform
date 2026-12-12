import { palette, withAlpha } from '../theme/palette';
import { useNavigate } from '@tanstack/react-router';
import { Box, IconButton, Typography } from '@mui/material';
import ArrowBackIcon from '@mui/icons-material/ArrowBack';
import PrintIcon from '@mui/icons-material/Print';

/**
 * "Printable Tests": A4 PDF practice papers (Year 3 Maths + English, 45 min each).
 * The PDFs live in public/printables and are made by scripts/printables.
 * Tapping a paper opens the PDF in a new tab, where it can be printed or shared.
 */

const PAPER_COUNT = 10;

const SUBJECTS = [
  {
    key: 'maths',
    title: 'Maths',
    emoji: '🔢',
    blurb: 'Part A NAPLAN-style · Part B Olympiad challenge',
    accent: palette.orange200,
    bg: palette.orange950,
  },
  {
    key: 'english',
    title: 'English',
    emoji: '📖',
    blurb: 'Reading · Spelling · Grammar · Challenge',
    accent: palette.amber275,
    bg: palette.brown400,
  },
] as const;

const C = {
  pageBg: `linear-gradient(160deg, ${palette.navy950} 0%, ${palette.brown650} 60%, ${palette.navy650} 100%)`,
  text: palette.white,
  muted: palette.orange150,
};

const pdfUrl = (subject: string, n: number) =>
  `${import.meta.env.BASE_URL}printables/year3-${subject}-paper${n}.pdf`;

function PrintablesSection() {
  const navigate = useNavigate();

  return (
    <Box
      sx={{
        minHeight: '100dvh',
        background: C.pageBg,
        px: { xs: 1.5, sm: 3 },
        py: 2,
      }}
    >
      <Box sx={{ maxWidth: 1000, mx: 'auto' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, mb: 1 }}>
          <IconButton
            aria-label="Back to home"
            onClick={() => navigate({ to: '/' })}
            sx={{
              color: C.text,
              border: `1px solid ${withAlpha(palette.white, 0.3)}`,
              borderRadius: '12px',
              '&:hover': { bgcolor: withAlpha(palette.white, 0.1) },
            }}
          >
            <ArrowBackIcon />
          </IconButton>
          <Typography
            variant="h4"
            component="h1"
            sx={{ fontWeight: 900, color: C.text, flex: 1, minWidth: 0 }}
          >
            🖨️ Printable Tests
          </Typography>
        </Box>
        <Typography sx={{ color: C.muted, mb: 3, fontSize: '1rem' }}>
          Year 3 practice papers to print on A4. Each paper takes about 45
          minutes, and the answers are on the last page. Tap a paper to open it,
          then use Share → Print (iPad) or the print button (computer).
        </Typography>

        <Box
          sx={{
            display: 'grid',
            gridTemplateColumns: { xs: '1fr', md: '1fr 1fr' },
            gap: 3,
          }}
        >
          {SUBJECTS.map(s => (
            <Box
              key={s.key}
              component="section"
              aria-labelledby={`printables-${s.key}`}
              sx={{
                borderRadius: '20px',
                border: `3px solid ${s.accent}`,
                bgcolor: withAlpha(s.bg, 0.55),
                p: 2,
              }}
            >
              <Typography
                id={`printables-${s.key}`}
                variant="h5"
                component="h2"
                sx={{ color: s.accent, fontWeight: 900 }}
              >
                {s.emoji} Year 3 {s.title}
              </Typography>
              <Typography sx={{ color: C.muted, mb: 2, fontSize: '0.9rem' }}>
                {s.blurb}
              </Typography>
              <Box
                sx={{
                  display: 'grid',
                  gridTemplateColumns: {
                    xs: '1fr 1fr',
                    sm: 'repeat(3, 1fr)',
                    md: '1fr 1fr',
                  },
                  gap: 1.5,
                }}
              >
                {Array.from({ length: PAPER_COUNT }, (_, i) => i + 1).map(n => (
                  <Box
                    key={n}
                    component="a"
                    href={pdfUrl(s.key, n)}
                    target="_blank"
                    rel="noopener"
                    aria-label={`Open Year 3 ${s.title} paper ${n} (PDF)`}
                    sx={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: 1,
                      minHeight: 56,
                      px: 2,
                      borderRadius: '14px',
                      textDecoration: 'none',
                      color: C.text,
                      bgcolor: withAlpha(palette.white, 0.08),
                      border: `1px solid ${withAlpha(s.accent, 0.5)}`,
                      fontWeight: 800,
                      fontSize: '1.05rem',
                      transition: 'transform 0.15s, background-color 0.15s',
                      '&:hover': {
                        bgcolor: withAlpha(s.accent, 0.2),
                        transform: 'translateY(-2px)',
                      },
                      '&:focus-visible': {
                        outline: `3px solid ${s.accent}`,
                        outlineOffset: 2,
                      },
                    }}
                  >
                    <PrintIcon sx={{ color: s.accent }} />
                    Paper {n}
                  </Box>
                ))}
              </Box>
            </Box>
          ))}
        </Box>
      </Box>
    </Box>
  );
}

export default PrintablesSection;
