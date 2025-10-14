/**
 * Risk Segment Pie Chart
 * Shows distribution of risk segments
 */

import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';
import { Card, CardContent, Typography } from '@mui/material';

const COLORS = {
  'Low Risk - High Need': '#2196F3',
  'Low Risk - Low Need': '#03A9F4',
  'High Risk - High Need': '#D32F2F',
  'High Risk - Low Need': '#FF5722',
};

const RiskSegmentPieChart = ({ data }) => {
  // Transform data for Recharts
  const chartData = data.segments?.map((segment) => ({
    name: segment.name,
    value: segment.count,
    percentage: segment.percentage,
  })) || [];

  const renderLabel = (entry) => {
    return `${entry.percentage.toFixed(1)}%`;
  };

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Risk Segment Distribution
        </Typography>
        <ResponsiveContainer width="100%" height={300}>
          <PieChart>
            <Pie
              data={chartData}
              cx="50%"
              cy="50%"
              labelLine={false}
              label={renderLabel}
              outerRadius={100}
              fill="#8884d8"
              dataKey="value"
            >
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[entry.name] || '#9E9E9E'} />
              ))}
            </Pie>
            <Tooltip formatter={(value, name, props) => [value, props.payload.name]} />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
};

export default RiskSegmentPieChart;
