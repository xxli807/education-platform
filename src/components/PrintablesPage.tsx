import { palette, withAlpha } from '../theme/palette';
import { useNavigate } from '@tanstack/react-router';
import { Box, IconButton, Typography } from '@mui/material';
import ArrowBackIcon from '@mui/icons-material/ArrowBack';
import PrintIcon from '@mui/icons-material/Print';
import type { PrintableCollection } from '../data/printables';

/**
 * A page of printable A4 PDF papers, grouped by subject.
 * Tapping a paper opens the PDF in a new tab, where it can be printed or shared.
 */
function PrintablesPage({ collection }: { collection: PrintableCollection }) {
  const navigate = useNavigate();
  const many = collection.sections.length > 2;

  return (
    <Box
      sx={{
        minHeight: '100dvh',
        background: collection.pageBg,
        px: { xs: 1.5, sm: 3 },
        py: 2,
      }}
    >
      <Box sx={{ maxWidth: many ? 1200 : 1000, mx: 'auto' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, mb: 1 }}>
          <IconButton
            aria-label="Back to home"
            onClick={() => navigate({ to: '/' })}
            sx={{
              color: palette.white,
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
            sx={{ fontWeight: 900, color: palette.white, flex: 1, minWidth: 0 }}
          >
            {collection.title}
          </Typography>
        </Box>
        <Typography sx={{ color: collection.muted, mb: 3, fontSize: '1rem' }}>
          {collection.intro}
        </Typography>

        <Box
          sx={{
            display: 'grid',
            gridTemplateColumns: {
              xs: '1fr',
              md: many ? 'repeat(3, 1fr)' : '1fr 1fr',
            },
            gap: 3,
          }}
        >
          {collection.sections.map(s => (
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
                {s.emoji} {s.title}
              </Typography>
              <Typography
                sx={{ color: collection.muted, mb: 2, fontSize: '0.9rem' }}
              >
                {s.blurb}
              </Typography>
              <Box
                sx={{
                  display: 'grid',
                  gridTemplateColumns: {
                    xs: '1fr 1fr',
                    sm: 'repeat(3, 1fr)',
                    md: many ? '1fr' : '1fr 1fr',
                  },
                  gap: 1.5,
                }}
              >
                {s.items.map(item => (
                  <Box
                    key={item.file}
                    component="a"
                    href={`${import.meta.env.BASE_URL}${item.file}`}
                    target="_blank"
                    rel="noopener"
                    aria-label={`Open ${s.title} ${item.label} (PDF)`}
                    sx={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: 1,
                      minHeight: 56,
                      px: 2,
                      borderRadius: '14px',
                      textDecoration: 'none',
                      color: palette.white,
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
                    {item.label}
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

export default PrintablesPage;
