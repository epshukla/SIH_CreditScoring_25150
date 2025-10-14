/**
 * CreditScoreBadge Component
 * Displays credit score with color-coded category
 */

import React from 'react';
import { Chip, Box, Typography } from '@mui/material';

const getCreditScoreColor = (score) => {
  if (score >= 800) return { bg: '#1B5E20', text: '#fff' }; // Exceptional
  if (score >= 740) return { bg: '#4CAF50', text: '#fff' }; // Very Good
  if (score >= 670) return { bg: '#8BC34A', text: '#000' }; // Good
  if (score >= 580) return { bg: '#FF9800', text: '#000' }; // Fair
  return { bg: '#F44336', text: '#fff' }; // Poor
};

const getCreditCategory = (score) => {
  if (score >= 800) return 'Exceptional';
  if (score >= 740) return 'Very Good';
  if (score >= 670) return 'Good';
  if (score >= 580) return 'Fair';
  return 'Poor';
};

const CreditScoreBadge = ({ score, showCategory = true, size = 'medium' }) => {
  const colors = getCreditScoreColor(score);
  const category = getCreditCategory(score);

  return (
    <Box display="flex" alignItems="center" gap={1}>
      <Chip
        label={score}
        sx={{
          backgroundColor: colors.bg,
          color: colors.text,
          fontWeight: 'bold',
          fontSize: size === 'large' ? '1.2rem' : '0.875rem',
        }}
        size={size}
      />
      {showCategory && (
        <Typography variant="body2" color="textSecondary">
          {category}
        </Typography>
      )}
    </Box>
  );
};

export default CreditScoreBadge;
