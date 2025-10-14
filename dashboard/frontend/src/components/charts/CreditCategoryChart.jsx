/**
 * Credit Category Bar Chart
 * Shows count by credit category (Poor, Fair, Good, Very Good, Exceptional)
 */

import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { Card, CardContent, Typography } from '@mui/material';

const CATEGORY_COLORS = {
  'Poor': '#F44336',
  'Fair': '#FF9800',
  'Good': '#8BC34A',
  'Very Good': '#4CAF50',
  'Exceptional': '#1B5E20',
};

const CreditCategoryChart = ({ data }) => {
  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Credit Category Distribution
        </Typography>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="category" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="count" name="Beneficiaries">
              {data.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={CATEGORY_COLORS[entry.category] || '#9E9E9E'} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
};

export default CreditCategoryChart;
