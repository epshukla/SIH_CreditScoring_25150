/**
 * Overview Dashboard Page
 * Main dashboard showing portfolio overview and key metrics
 */

import React, { useState, useEffect } from 'react';
import { Grid, Typography, Box, Alert } from '@mui/material';
import {
  People as PeopleIcon,
  TrendingUp as TrendingUpIcon,
  AttachMoney as MoneyIcon,
  Warning as WarningIcon,
  Assignment as AssignmentIcon,
  TrendingDown as TrendingDownIcon,
  PieChart as PieChartIcon,
} from '@mui/icons-material';

import { MetricCard, LoadingSpinner, ErrorMessage } from '../../components/common';
import {
  CreditScoreDistributionChart,
  RiskSegmentPieChart,
  CreditCategoryChart,
} from '../../components/charts';
import {
  getOverviewStats,
  getRiskSegments,
  getCreditDistribution,
  getDatasetMetadata,
} from '../../services/api';

const OverviewPage = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [stats, setStats] = useState(null);
  const [riskSegments, setRiskSegments] = useState(null);
  const [creditDistribution, setCreditDistribution] = useState(null);
  const [metadata, setMetadata] = useState(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Fetch all data in parallel
      const [statsData, segmentsData, distributionData, metadataData] = await Promise.all([
        getOverviewStats(),
        getRiskSegments(),
        getCreditDistribution(),
        getDatasetMetadata(),
      ]);

      setStats(statsData);
      setRiskSegments(segmentsData);
      setCreditDistribution(distributionData);
      setMetadata(metadataData);
    } catch (err) {
      console.error('Error loading overview data:', err);
      setError('Failed to load dashboard data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // Calculate credit category distribution from credit distribution data
  const getCreditCategoryData = () => {
    if (!creditDistribution || !creditDistribution.bins) return [];

    const categories = {
      'Poor': 0,
      'Fair': 0,
      'Good': 0,
      'Very Good': 0,
      'Exceptional': 0,
    };

    creditDistribution.bins.forEach((bin, index) => {
      const [start] = bin.split('-').map(Number);
      const count = creditDistribution.counts[index];

      if (start < 580) categories['Poor'] += count;
      else if (start < 670) categories['Fair'] += count;
      else if (start < 740) categories['Good'] += count;
      else if (start < 800) categories['Very Good'] += count;
      else categories['Exceptional'] += count;
    });

    return Object.entries(categories).map(([category, count]) => ({
      category,
      count,
    }));
  };

  if (loading) {
    return <LoadingSpinner message="Loading dashboard..." />;
  }

  if (error) {
    return <ErrorMessage message={error} />;
  }

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0,
    }).format(value);
  };

  const formatNumber = (value) => {
    return new Intl.NumberFormat('en-IN').format(value);
  };

  return (
    <Box>
      {/* Page Header */}
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" gutterBottom>
          Portfolio Overview
        </Typography>
        <Typography variant="body1" color="textSecondary">
          Credit scoring dashboard for NBCFDC beneficiaries
        </Typography>
      </Box>

      {/* Key Metrics Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Total Beneficiaries"
            value={formatNumber(stats?.total_beneficiaries || 0)}
            subtitle={`${formatNumber(stats?.active_loans || 0)} active loans`}
            icon={<PeopleIcon sx={{ fontSize: 40, color: 'primary.main' }} />}
            color="primary.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            analysis={metadata?.metrics?.total_beneficiaries?.analysis || 'Count of unique beneficiary records in dataset'}
          />
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Average Credit Score"
            value={stats?.avg_credit_score?.toFixed(0) || '0'}
            subtitle="Out of 850"
            icon={<TrendingUpIcon sx={{ fontSize: 40, color: 'success.main' }} />}
            color="success.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            model={metadata?.models?.xgboost_default_predictor?.name || 'XGBoost Default Prediction Model'}
            analysis={metadata?.metrics?.avg_credit_score?.analysis || 'Converted from default probability to FICO-style 300-850 score'}
          />
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Total Portfolio"
            value={formatCurrency(stats?.total_loan_portfolio || 0)}
            subtitle={`Avg: ${formatCurrency(stats?.avg_loan_amount || 0)}`}
            icon={<MoneyIcon sx={{ fontSize: 40, color: 'info.main' }} />}
            color="info.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            analysis={metadata?.metrics?.total_portfolio?.analysis || 'Sum of loan_amount column across all beneficiaries'}
          />
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Default Rate"
            value={`${stats?.default_rate?.toFixed(2) || 0}%`}
            subtitle="Portfolio at risk"
            icon={<WarningIcon sx={{ fontSize: 40, color: 'error.main' }} />}
            color="error.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            analysis={metadata?.metrics?.default_rate?.analysis || 'Percentage of beneficiaries with is_default=1 (synthetic repayment data)'}
          />
        </Grid>
      </Grid>

      {/* Charts Row 1 */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} md={8}>
          <CreditScoreDistributionChart data={creditDistribution || { bins: [], counts: [] }} />
        </Grid>

        <Grid item xs={12} md={4}>
          <RiskSegmentPieChart data={riskSegments || { segments: [], total: 0 }} />
        </Grid>
      </Grid>

      {/* Charts Row 2 */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} md={6}>
          <CreditCategoryChart data={getCreditCategoryData()} />
        </Grid>
      </Grid>

      {/* Portfolio Insights Row */}
      <Box sx={{ mb: 2 }}>
        <Typography variant="h5" gutterBottom>
          Portfolio Insights
        </Typography>
      </Box>
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={4}>
          <MetricCard
            title="Active Loan Rate"
            value={`${((stats?.active_loans / stats?.total_beneficiaries) * 100).toFixed(1)}%`}
            subtitle={`${formatNumber(stats?.active_loans || 0)} of ${formatNumber(stats?.total_beneficiaries || 0)} beneficiaries`}
            icon={<AssignmentIcon sx={{ fontSize: 40, color: 'info.main' }} />}
            color="info.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            analysis={metadata?.metrics?.active_loan_rate?.analysis || 'Calculated from loan_status column (Current vs. Fully Paid/Default)'}
          />
        </Grid>

        <Grid item xs={12} sm={6} md={4}>
          <MetricCard
            title="Average Wealth Index"
            value={`${stats?.avg_wealth_index?.toFixed(1) || 0}/100`}
            subtitle="Socio-economic indicator"
            icon={<TrendingDownIcon sx={{ fontSize: 40, color: 'success.main' }} />}
            color="success.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            analysis={metadata?.metrics?.avg_wealth_index?.analysis || 'Composite index based on income, assets, and education level'}
          />
        </Grid>

        <Grid item xs={12} sm={6} md={4}>
          <MetricCard
            title="Dominant Risk Segment"
            value={`${riskSegments?.segments?.[0]?.percentage?.toFixed(1) || 0}%`}
            subtitle={riskSegments?.segments?.[0]?.name || 'Unknown'}
            icon={<PieChartIcon sx={{ fontSize: 40, color: 'warning.main' }} />}
            color="warning.main"
            dataSource={metadata?.datasets?.rural_credit_with_scores ?
              `${metadata.datasets.rural_credit_with_scores.name} (Kaggle: ${metadata.datasets.rural_credit_with_scores.kaggle_url || 'N/A'}, Local: ${metadata.datasets.rural_credit_with_scores.local_path})` :
              'rural_credit_with_scores.csv'}
            analysis={metadata?.metrics?.risk_segments?.analysis || 'Risk segments from 2x2 matrix: Default Risk vs. Financial Need'}
          />
        </Grid>
      </Grid>
    </Box>
  );
};

export default OverviewPage;
