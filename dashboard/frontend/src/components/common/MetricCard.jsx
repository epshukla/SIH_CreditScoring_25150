/**
 * MetricCard Component
 * Displays a key metric with title, value, and optional icon
 * Supports developer insights mode to show data source and methodology
 */

import React from 'react';
import { Card, CardContent, Typography, Box, IconButton, Tooltip } from '@mui/material';
import { Info as InfoIcon } from '@mui/icons-material';
import { useDeveloperInsights } from '../../contexts/DeveloperInsightsContext';

const MetricCard = ({
  title,
  value,
  subtitle,
  icon,
  color = 'primary',
  // Developer insights metadata
  dataSource = null,
  model = null,
  analysis = null,
}) => {
  const { enabled: devInsightsEnabled } = useDeveloperInsights();

  // Build developer insights tooltip content
  const buildInsightsTooltip = () => {
    const lines = [];
    if (dataSource) lines.push(`Data Source: ${dataSource}`);
    if (model) lines.push(`Model: ${model}`);
    if (analysis) lines.push(`Analysis: ${analysis}`);
    return lines.join('\n');
  };

  const hasInsights = dataSource || model || analysis;

  return (
    <Card
      sx={{
        height: '100%',
        position: 'relative',
        overflow: 'visible',
        transition: 'all 0.3s ease-in-out',
        '&:hover': {
          transform: 'translateY(-4px)',
          boxShadow: 6,
        },
      }}
    >
      <CardContent>
        <Box display="flex" justifyContent="space-between" alignItems="flex-start">
          <Box flex={1}>
            <Box display="flex" alignItems="center" gap={0.5}>
              <Typography color="textSecondary" gutterBottom variant="body2">
                {title}
              </Typography>
              {devInsightsEnabled && hasInsights && (
                <Tooltip
                  title={
                    <Box sx={{ whiteSpace: 'pre-line', p: 0.5 }}>
                      {dataSource && (
                        <Typography variant="caption" display="block" sx={{ mb: 0.5 }}>
                          <strong>Data Source:</strong> {dataSource}
                        </Typography>
                      )}
                      {model && (
                        <Typography variant="caption" display="block" sx={{ mb: 0.5 }}>
                          <strong>Model:</strong> {model}
                        </Typography>
                      )}
                      {analysis && (
                        <Typography variant="caption" display="block">
                          <strong>Analysis:</strong> {analysis}
                        </Typography>
                      )}
                    </Box>
                  }
                  arrow
                  placement="top"
                >
                  <IconButton
                    size="small"
                    sx={{
                      p: 0.25,
                      color: 'info.main',
                      '&:hover': { backgroundColor: 'info.lighter' }
                    }}
                  >
                    <InfoIcon sx={{ fontSize: 16 }} />
                  </IconButton>
                </Tooltip>
              )}
            </Box>
            <Typography variant="h4" component="div" color={color}>
              {value}
            </Typography>
            {subtitle && (
              <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
                {subtitle}
              </Typography>
            )}
          </Box>
          {icon && (
            <Box
              sx={{
                backgroundColor: `${color}.light`,
                borderRadius: 2,
                p: 1,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                transition: 'transform 0.3s ease-in-out',
                '&:hover': {
                  transform: 'scale(1.1) rotate(5deg)',
                },
              }}
            >
              {icon}
            </Box>
          )}
        </Box>
      </CardContent>
    </Card>
  );
};

export default MetricCard;
