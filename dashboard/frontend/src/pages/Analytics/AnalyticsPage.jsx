/**
 * Analytics Dashboard Page
 * Advanced visualizations and analytics for credit portfolio
 */

import React, { useState, useEffect } from 'react';
import { Grid, Typography, Box } from '@mui/material';
import { LoadingSpinner, ErrorMessage } from '../../components/common';
import {
  CityAnalysisChart,
  BusinessAnalysisChart,
  IncomeDistributionChart,
  CreditScoreDistributionChart,
  RiskSegmentPieChart,
} from '../../components/charts';
import {
  getCityAnalysis,
  getBusinessAnalysis,
  getIncomeDistribution,
  getCreditDistribution,
  getRiskSegments,
} from '../../services/api';

const AnalyticsPage = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [cityData, setCityData] = useState([]);
  const [businessData, setBusinessData] = useState([]);
  const [incomeData, setIncomeData] = useState({});
  const [creditDistribution, setCreditDistribution] = useState({});
  const [riskSegments, setRiskSegments] = useState({});

  useEffect(() => {
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      setLoading(true);
      setError(null);

      // Fetch all analytics data in parallel
      const [city, business, income, credit, risk] = await Promise.all([
        getCityAnalysis(),
        getBusinessAnalysis(),
        getIncomeDistribution(),
        getCreditDistribution(),
        getRiskSegments(),
      ]);

      setCityData(city);
      setBusinessData(business);
      setIncomeData(income);
      setCreditDistribution(credit);
      setRiskSegments(risk);
    } catch (err) {
      console.error('Error loading analytics:', err);
      setError('Failed to load analytics data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading analytics..." />;
  }

  if (error) {
    return <ErrorMessage message={error} />;
  }

  return (
    <Box>
      {/* Page Header */}
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" gutterBottom>
          Analytics Dashboard
        </Typography>
        <Typography variant="body1" color="textSecondary">
          Comprehensive analysis of credit portfolio, demographics, and risk factors
        </Typography>
      </Box>

      {/* Row 1: Credit Distribution and Risk Segments */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} md={8}>
          <CreditScoreDistributionChart data={creditDistribution} />
        </Grid>
        <Grid item xs={12} md={4}>
          <RiskSegmentPieChart data={riskSegments} />
        </Grid>
      </Grid>

      {/* Row 2: Income Distribution */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12}>
          <IncomeDistributionChart data={incomeData} />
        </Grid>
      </Grid>

      {/* Row 3: City Analysis */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12}>
          <CityAnalysisChart data={cityData} />
        </Grid>
      </Grid>

      {/* Row 4: Business Analysis */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12}>
          <BusinessAnalysisChart data={businessData} />
        </Grid>
      </Grid>
    </Box>
  );
};

export default AnalyticsPage;
