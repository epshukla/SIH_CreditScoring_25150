/**
 * RiskSegmentBadge Component
 * Displays risk segment with color coding
 */

import React from 'react';
import { Chip } from '@mui/material';

const getRiskSegmentColor = (segment) => {
  const colors = {
    'Low Risk - High Need': { bg: '#2196F3', text: '#fff' },
    'Low Risk - Low Need': { bg: '#03A9F4', text: '#fff' },
    'High Risk - High Need': { bg: '#D32F2F', text: '#fff' },
    'High Risk - Low Need': { bg: '#FF5722', text: '#fff' },
  };
  return colors[segment] || { bg: '#9E9E9E', text: '#fff' };
};

const RiskSegmentBadge = ({ segment, size = 'small' }) => {
  const colors = getRiskSegmentColor(segment);

  return (
    <Chip
      label={segment}
      sx={{
        backgroundColor: colors.bg,
        color: colors.text,
        fontWeight: 'bold',
      }}
      size={size}
    />
  );
};

export default RiskSegmentBadge;
