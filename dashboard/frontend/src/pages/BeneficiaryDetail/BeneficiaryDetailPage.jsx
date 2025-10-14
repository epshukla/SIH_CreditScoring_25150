/**
 * Beneficiary Detail Page
 * Shows detailed profile and SHAP explanation for a specific beneficiary
 */

import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Grid,
  Typography,
  Box,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableRow,
  Button,
  Divider,
  Alert,
} from '@mui/material';
import { ArrowBack as BackIcon } from '@mui/icons-material';
import { LoadingSpinner, ErrorMessage, CreditScoreBadge, RiskSegmentBadge } from '../../components/common';
import ShapWaterfallChart from '../../components/beneficiary/ShapWaterfallChart';
import { getBeneficiaryById, getShapExplanation } from '../../services/api';

const BeneficiaryDetailPage = () => {
  const { id } = useParams();
  const navigate = useNavigate();

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [beneficiary, setBeneficiary] = useState(null);
  const [shapData, setShapData] = useState(null);

  useEffect(() => {
    loadBeneficiaryData();
  }, [id]);

  const loadBeneficiaryData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Fetch beneficiary details and SHAP explanation in parallel
      const [beneficiaryData, shapExplanation] = await Promise.all([
        getBeneficiaryById(id),
        getShapExplanation(id),
      ]);

      setBeneficiary(beneficiaryData);
      setShapData(shapExplanation);
    } catch (err) {
      console.error('Error loading beneficiary data:', err);
      setError('Failed to load beneficiary data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0,
    }).format(value || 0);
  };

  const formatPercentage = (value) => {
    return `${(value * 100).toFixed(2)}%`;
  };

  if (loading) {
    return <LoadingSpinner message="Loading beneficiary details..." />;
  }

  if (error) {
    return (
      <Box>
        <Button startIcon={<BackIcon />} onClick={() => navigate('/beneficiaries')} sx={{ mb: 2 }}>
          Back to List
        </Button>
        <ErrorMessage message={error} />
      </Box>
    );
  }

  if (!beneficiary) {
    return (
      <Box>
        <Button startIcon={<BackIcon />} onClick={() => navigate('/beneficiaries')} sx={{ mb: 2 }}>
          Back to List
        </Button>
        <Alert severity="warning">Beneficiary not found</Alert>
      </Box>
    );
  }

  return (
    <Box>
      {/* Header */}
      <Box sx={{ mb: 3 }}>
        <Button startIcon={<BackIcon />} onClick={() => navigate('/beneficiaries')} sx={{ mb: 2 }}>
          Back to List
        </Button>
        <Typography variant="h4" gutterBottom>
          Beneficiary Profile #{beneficiary.Id}
        </Typography>
        <Typography variant="body1" color="textSecondary">
          Comprehensive credit profile and risk analysis
        </Typography>
      </Box>

      {/* Key Metrics Row */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Typography variant="body2" color="textSecondary" gutterBottom>
              Credit Score
            </Typography>
            <Box sx={{ display: 'flex', justifyContent: 'center', my: 1 }}>
              <CreditScoreBadge score={beneficiary.credit_score} showCategory size="large" />
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Typography variant="body2" color="textSecondary" gutterBottom>
              Default Risk
            </Typography>
            <Typography variant="h4" color="error.main">
              {formatPercentage(beneficiary.default_probability || 0)}
            </Typography>
            <Typography variant="caption" color="textSecondary">
              Probability of default
            </Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Typography variant="body2" color="textSecondary" gutterBottom>
              Risk Segment
            </Typography>
            <Box sx={{ display: 'flex', justifyContent: 'center', my: 1 }}>
              <RiskSegmentBadge segment={beneficiary.risk_segment} size="medium" />
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Typography variant="body2" color="textSecondary" gutterBottom>
              Wealth Index
            </Typography>
            <Typography variant="h4" color="success.main">
              {beneficiary.wealth_index?.toFixed(1) || 'N/A'}/100
            </Typography>
            <Typography variant="caption" color="textSecondary">
              Socio-economic indicator
            </Typography>
          </Paper>
        </Grid>
      </Grid>

      {/* Profile Information and Loan Details */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        {/* Personal Information */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Personal Information
            </Typography>
            <Divider sx={{ mb: 2 }} />
            <Table size="small">
              <TableBody>
                <TableRow>
                  <TableCell><strong>ID</strong></TableCell>
                  <TableCell>{beneficiary.Id}</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Age</strong></TableCell>
                  <TableCell>{beneficiary.age} years</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Gender</strong></TableCell>
                  <TableCell>{beneficiary.sex === 'M' ? 'Male' : 'Female'}</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>City</strong></TableCell>
                  <TableCell>{beneficiary.city || 'N/A'}</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Annual Income</strong></TableCell>
                  <TableCell>{formatCurrency(beneficiary.annual_income)}</TableCell>
                </TableRow>
                {beneficiary.primary_business && (
                  <TableRow>
                    <TableCell><strong>Primary Business</strong></TableCell>
                    <TableCell>{beneficiary.primary_business}</TableCell>
                  </TableRow>
                )}
                {beneficiary.education_level && (
                  <TableRow>
                    <TableCell><strong>Education</strong></TableCell>
                    <TableCell>{beneficiary.education_level}</TableCell>
                  </TableRow>
                )}
              </TableBody>
            </Table>
          </Paper>
        </Grid>

        {/* Loan Information */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Loan Information
            </Typography>
            <Divider sx={{ mb: 2 }} />
            <Table size="small">
              <TableBody>
                <TableRow>
                  <TableCell><strong>Loan Amount</strong></TableCell>
                  <TableCell>{formatCurrency(beneficiary.loan_amount)}</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Loan Status</strong></TableCell>
                  <TableCell>{beneficiary.loan_status || 'N/A'}</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Credit Category</strong></TableCell>
                  <TableCell>{beneficiary.credit_category || 'N/A'}</TableCell>
                </TableRow>
                {beneficiary.days_past_due !== undefined && beneficiary.days_past_due !== null && (
                  <TableRow>
                    <TableCell><strong>Days Past Due</strong></TableCell>
                    <TableCell>{beneficiary.days_past_due} days</TableCell>
                  </TableRow>
                )}
                {beneficiary.total_loan_amount && (
                  <TableRow>
                    <TableCell><strong>Total Loan Amount</strong></TableCell>
                    <TableCell>{formatCurrency(beneficiary.total_loan_amount)}</TableCell>
                  </TableRow>
                )}
                {beneficiary.monthly_debt && (
                  <TableRow>
                    <TableCell><strong>Monthly Debt</strong></TableCell>
                    <TableCell>{formatCurrency(beneficiary.monthly_debt)}</TableCell>
                  </TableRow>
                )}
              </TableBody>
            </Table>
          </Paper>
        </Grid>
      </Grid>

      {/* SHAP Explanation */}
      <Grid container spacing={3}>
        <Grid item xs={12}>
          <ShapWaterfallChart data={shapData} />
        </Grid>
      </Grid>

      {/* Additional Info Alert */}
      {shapData && (
        <Box sx={{ mt: 3 }}>
          <Alert severity="info">
            <Typography variant="body2">
              The SHAP (SHapley Additive exPlanations) analysis shows which features have the most significant impact on this beneficiary's credit score.
              Red bars indicate features that increase default risk, while green bars indicate features that decrease it.
              The magnitude of each bar represents the strength of that feature's influence.
            </Typography>
          </Alert>
        </Box>
      )}
    </Box>
  );
};

export default BeneficiaryDetailPage;
