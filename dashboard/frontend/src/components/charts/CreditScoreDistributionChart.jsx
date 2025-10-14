/**
 * Credit Score Distribution Chart
 * Bar chart showing distribution of credit scores
 */

import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Card, CardContent, Typography } from '@mui/material';

const CreditScoreDistributionChart = ({ data }) => {
  // Transform data for Recharts
  const chartData = data.bins?.map((bin, index) => ({
    range: bin,
    count: data.counts[index],
  })) || [];

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Credit Score Distribution
        </Typography>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="range" angle={-45} textAnchor="end" height={80} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="count" fill="#1976d2" name="Beneficiaries" />
          </BarChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
};

export default CreditScoreDistributionChart;
