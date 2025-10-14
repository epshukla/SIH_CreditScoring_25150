/**
 * Feature Importance Chart Component
 * Shows the most important features in the credit scoring model with animations
 */

import React, { useState } from 'react';
import { Card, CardContent, Typography, Box } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';

const FeatureImportanceChart = ({ data }) => {
  const [activeIndex, setActiveIndex] = useState(null);

  if (!data || !data.features || data.features.length === 0) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6">Feature Importance</Typography>
          <Typography variant="body2" color="textSecondary">No data available</Typography>
        </CardContent>
      </Card>
    );
  }

  // Custom tooltip
  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      return (
        <Box
          sx={{
            bgcolor: 'background.paper',
            p: 2,
            border: 1,
            borderColor: 'primary.main',
            borderRadius: 2,
            boxShadow: 3,
          }}
        >
          <Typography variant="subtitle2" sx={{ fontWeight: 'bold', mb: 1 }}>
            {payload[0].payload.feature}
          </Typography>
          <Typography variant="body2" color="primary">
            Importance: {payload[0].value.toFixed(4)}
          </Typography>
        </Box>
      );
    }
    return null;
  };

  return (
    <Card sx={{ transition: 'box-shadow 0.3s', '&:hover': { boxShadow: 6 } }}>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Top {data.features.length} Most Important Features
        </Typography>
        <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
          Features ranked by their contribution to model predictions (out of {data.total_features} total features)
        </Typography>
        <ResponsiveContainer width="100%" height={500}>
          <BarChart
            data={data.features}
            layout="vertical"
            margin={{ top: 5, right: 30, left: 150, bottom: 5 }}
          >
            <defs>
              <linearGradient id="colorFeature" x1="0" y1="0" x2="1" y2="0">
                <stop offset="5%" stopColor="#1976d2" stopOpacity={0.9} />
                <stop offset="95%" stopColor="#1976d2" stopOpacity={0.4} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
            <XAxis type="number" tick={{ fontSize: 12 }} />
            <YAxis
              type="category"
              dataKey="feature"
              width={140}
              tick={{ fontSize: 11 }}
            />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(25, 118, 210, 0.1)' }} />
            <Legend wrapperStyle={{ paddingTop: '10px' }} />
            <Bar
              dataKey="importance"
              fill="url(#colorFeature)"
              name="Importance Score"
              animationDuration={1200}
              animationBegin={0}
              onMouseEnter={(_, index) => setActiveIndex(index)}
              onMouseLeave={() => setActiveIndex(null)}
              radius={[0, 8, 8, 0]}
            >
              {data.features.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={activeIndex === index ? '#1565c0' : 'url(#colorFeature)'}
                  style={{
                    filter: activeIndex === index ? 'brightness(1.15)' : 'none',
                    transition: 'all 0.3s'
                  }}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
};

export default FeatureImportanceChart;
