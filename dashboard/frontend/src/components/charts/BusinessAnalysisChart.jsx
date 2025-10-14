/**
 * Business Analysis Chart Component
 * Shows business type distribution with credit metrics and animations
 */

import React, { useState } from 'react';
import { Card, CardContent, Typography, Box } from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';

const BusinessAnalysisChart = ({ data }) => {
  const [activeIndex, setActiveIndex] = useState(null);

  if (!data || data.length === 0) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6">Business Type Analysis</Typography>
          <Typography variant="body2" color="textSecondary">No data available</Typography>
        </CardContent>
      </Card>
    );
  }

  const COLORS = ['#1976d2', '#2196f3', '#4caf50', '#8bc34a', '#ff9800', '#f44336', '#9c27b0', '#e91e63'];

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      const data = payload[0].payload;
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
            {data.business}
          </Typography>
          <Typography variant="body2" sx={{ mb: 0.5 }}>
            Count: {data.count.toLocaleString()}
          </Typography>
          <Typography variant="body2" sx={{ mb: 0.5, color: '#4caf50' }}>
            Avg Credit Score: {data.avg_credit_score.toFixed(0)}
          </Typography>
          <Typography variant="body2" sx={{ mb: 0.5, color: '#ff9800' }}>
            Avg Loan: ₹{(data.avg_loan_amount / 1000).toFixed(1)}k
          </Typography>
          <Typography variant="body2" sx={{ color: '#f44336' }}>
            Default Rate: {data.default_rate.toFixed(2)}%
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
          Business Type Distribution
        </Typography>
        <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
          Credit metrics by primary business type
        </Typography>
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={data} margin={{ top: 5, right: 30, left: 20, bottom: 120 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
            <XAxis
              dataKey="business"
              angle={-45}
              textAnchor="end"
              height={120}
              tick={{ fontSize: 11 }}
            />
            <YAxis tick={{ fontSize: 12 }} />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(25, 118, 210, 0.1)' }} />
            <Legend wrapperStyle={{ paddingTop: '10px' }} />
            <Bar
              dataKey="count"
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
                  fill={COLORS[index % COLORS.length]}
                  style={{
                    filter: activeIndex === index ? 'brightness(1.2)' : 'brightness(1)',
                    transition: 'all 0.3s',
                    opacity: activeIndex === null || activeIndex === index ? 1 : 0.6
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

export default BusinessAnalysisChart;
