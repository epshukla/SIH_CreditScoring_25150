/**
 * SHAP Waterfall Chart Component
 * Displays SHAP feature impacts in a waterfall format
 */

import React from 'react';
import { Card, CardContent, Typography, Box } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell, ReferenceLine } from 'recharts';

const ShapWaterfallChart = ({ data }) => {
  if (!data || !data.feature_impacts || data.feature_impacts.length === 0) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            Feature Impact Analysis (SHAP)
          </Typography>
          <Typography variant="body2" color="textSecondary">
            No SHAP data available
          </Typography>
        </CardContent>
      </Card>
    );
  }

  // Take top 10 features for readability
  const topFeatures = data.feature_impacts.slice(0, 10);

  // Prepare chart data
  const chartData = topFeatures.map((feature) => ({
    feature: feature.feature,
    impact: feature.impact,
    value: feature.value,
    absImpact: Math.abs(feature.impact),
  }));

  // Sort by impact (positive to negative)
  chartData.sort((a, b) => b.impact - a.impact);

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      const data = payload[0].payload;
      return (
        <Box sx={{ bgcolor: 'background.paper', p: 1.5, border: 1, borderColor: 'divider', borderRadius: 1 }}>
          <Typography variant="body2" sx={{ fontWeight: 'bold' }}>
            {data.feature}
          </Typography>
          <Typography variant="body2" color="textSecondary">
            Value: {typeof data.value === 'number' ? data.value.toFixed(2) : data.value}
          </Typography>
          <Typography variant="body2" color={data.impact > 0 ? 'error.main' : 'success.main'}>
            Impact: {data.impact > 0 ? '+' : ''}{data.impact.toFixed(4)}
          </Typography>
          <Typography variant="caption" color="textSecondary">
            {data.impact > 0 ? 'Increases default risk' : 'Decreases default risk'}
          </Typography>
        </Box>
      );
    }
    return null;
  };

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Feature Impact Analysis (SHAP)
        </Typography>
        <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
          Top {topFeatures.length} features influencing the credit score prediction. Red bars increase default risk, green bars decrease it.
        </Typography>

        <ResponsiveContainer width="100%" height={400}>
          <BarChart
            data={chartData}
            layout="vertical"
            margin={{ top: 5, right: 30, left: 150, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis type="number" />
            <YAxis type="category" dataKey="feature" width={140} />
            <Tooltip content={<CustomTooltip />} />
            <ReferenceLine x={0} stroke="#666" />
            <Bar dataKey="impact" name="SHAP Value">
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.impact > 0 ? '#f44336' : '#4caf50'} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>

        <Box sx={{ mt: 2, p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
          <Typography variant="body2" color="textSecondary">
            <strong>Base Value (Population Average):</strong> {data.base_value?.toFixed(4) || 'N/A'}
          </Typography>
          <Typography variant="body2" color="textSecondary">
            <strong>Predicted Default Probability:</strong> {data.prediction ? `${(data.prediction * 100).toFixed(2)}%` : 'N/A'}
          </Typography>
          <Typography variant="body2" color="textSecondary">
            <strong>Credit Score:</strong> {data.credit_score || 'N/A'}
          </Typography>
        </Box>
      </CardContent>
    </Card>
  );
};

export default ShapWaterfallChart;
