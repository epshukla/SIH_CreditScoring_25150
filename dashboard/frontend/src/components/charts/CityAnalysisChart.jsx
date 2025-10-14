/**
 * City Analysis Chart Component
 * Shows top cities by beneficiary count with credit scores and default rates
 */

import React, { useState } from 'react';
import { Card, CardContent, Typography, Box } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';

const CityAnalysisChart = ({ data }) => {
  const [activeIndex, setActiveIndex] = useState(null);

  if (!data || data.length === 0) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6">City Analysis</Typography>
          <Typography variant="body2" color="textSecondary">No data available</Typography>
        </CardContent>
      </Card>
    );
  }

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
            {payload[0].payload.city}
          </Typography>
          <Typography variant="body2" sx={{ color: '#1976d2', mb: 0.5 }}>
            Beneficiaries: {payload[0].value.toLocaleString()}
          </Typography>
          <Typography variant="body2" sx={{ color: '#4caf50', mb: 0.5 }}>
            Avg Credit Score: {payload[0].payload.avg_credit_score.toFixed(0)}
          </Typography>
          <Typography variant="body2" sx={{ color: '#f44336' }}>
            Default Rate: {payload[0].payload.default_rate.toFixed(2)}%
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
          Top Cities by Beneficiary Count
        </Typography>
        <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
          Cities with the most beneficiaries and their average credit metrics
        </Typography>
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={data} margin={{ top: 5, right: 30, left: 20, bottom: 80 }}>
            <defs>
              <linearGradient id="colorCity" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#1976d2" stopOpacity={0.9} />
                <stop offset="95%" stopColor="#1976d2" stopOpacity={0.4} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
            <XAxis
              dataKey="city"
              angle={-45}
              textAnchor="end"
              height={100}
              tick={{ fontSize: 11 }}
            />
            <YAxis tick={{ fontSize: 12 }} />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(25, 118, 210, 0.1)' }} />
            <Legend wrapperStyle={{ paddingTop: '10px' }} />
            <Bar
              dataKey="count"
              fill="url(#colorCity)"
              name="Beneficiaries"
              animationDuration={1200}
              animationBegin={0}
              onMouseEnter={(_, index) => setActiveIndex(index)}
              onMouseLeave={() => setActiveIndex(null)}
              radius={[8, 8, 0, 0]}
            >
              {data.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={activeIndex === index ? '#1565c0' : 'url(#colorCity)'}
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

export default CityAnalysisChart;
