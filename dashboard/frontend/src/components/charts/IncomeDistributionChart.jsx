/**
 * Income Distribution Chart Component
 * Shows income distribution across beneficiaries with animations
 */

import React, { useState } from 'react';
import { Card, CardContent, Typography, Box } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';

const IncomeDistributionChart = ({ data }) => {
  const [activeIndex, setActiveIndex] = useState(null);

  if (!data || !data.bins || data.bins.length === 0) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6">Income Distribution</Typography>
          <Typography variant="body2" color="textSecondary">No data available</Typography>
        </CardContent>
      </Card>
    );
  }

  const chartData = data.bins.map((bin, index) => ({
    range: bin,
    count: data.counts[index],
  }));

  // Custom tooltip
  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      return (
        <Box
          sx={{
            bgcolor: 'background.paper',
            p: 2,
            border: 1,
            borderColor: 'success.main',
            borderRadius: 2,
            boxShadow: 3,
          }}
        >
          <Typography variant="subtitle2" sx={{ fontWeight: 'bold', mb: 1 }}>
            {payload[0].payload.range}
          </Typography>
          <Typography variant="body2" color="success.main">
            Beneficiaries: {payload[0].value.toLocaleString()}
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
          Annual Income Distribution
        </Typography>
        <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
          Distribution of beneficiaries by income range
        </Typography>
        <ResponsiveContainer width="100%" height={350}>
          <BarChart data={chartData} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
            <defs>
              <linearGradient id="colorIncome" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#4caf50" stopOpacity={0.9} />
                <stop offset="95%" stopColor="#4caf50" stopOpacity={0.4} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
            <XAxis dataKey="range" tick={{ fontSize: 12 }} />
            <YAxis tick={{ fontSize: 12 }} />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(76, 175, 80, 0.1)' }} />
            <Legend wrapperStyle={{ paddingTop: '10px' }} />
            <Bar
              dataKey="count"
              fill="url(#colorIncome)"
              name="Beneficiaries"
              animationDuration={1000}
              animationBegin={0}
              onMouseEnter={(_, index) => setActiveIndex(index)}
              onMouseLeave={() => setActiveIndex(null)}
              radius={[8, 8, 0, 0]}
            >
              {chartData.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={activeIndex === index ? '#388e3c' : 'url(#colorIncome)'}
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

export default IncomeDistributionChart;
