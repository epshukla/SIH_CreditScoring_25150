/**
 * Model Insights Page
 * Shows model performance metrics and feature importance
 */

import React, { useState, useEffect } from 'react';
import {
  Grid,
  Typography,
  Box,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableRow,
  Alert,
  Chip,
} from '@mui/material';
import { LoadingSpinner, ErrorMessage } from '../../components/common';
import FeatureImportanceChart from '../../components/charts/FeatureImportanceChart';
import { getModelPerformance, getFeatureImportance } from '../../services/api';

const ModelInsightsPage = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [performance, setPerformance] = useState(null);
  const [featureImportance, setFeatureImportance] = useState(null);

  useEffect(() => {
    loadModelInsights();
  }, []);

  const loadModelInsights = async () => {
    try {
      setLoading(true);
      setError(null);

      const [perfData, featData] = await Promise.all([
        getModelPerformance(),
        getFeatureImportance(),
      ]);

      setPerformance(perfData);
      setFeatureImportance(featData);
    } catch (err) {
      console.error('Error loading model insights:', err);
      setError('Failed to load model insights. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const formatPercentage = (value) => `${(value * 100).toFixed(2)}%`;

  const renderConfusionMatrix = (matrix) => {
    if (!matrix || matrix.length !== 2) return null;

    return (
      <Table size="small">
        <TableHead>
          <TableRow>
            <TableCell></TableCell>
            <TableCell align="center"><strong>Predicted: No Default</strong></TableCell>
            <TableCell align="center"><strong>Predicted: Default</strong></TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          <TableRow>
            <TableCell><strong>Actual: No Default</strong></TableCell>
            <TableCell align="center" sx={{ bgcolor: '#e8f5e9' }}>{matrix[0][0].toLocaleString()}</TableCell>
            <TableCell align="center" sx={{ bgcolor: '#ffebee' }}>{matrix[0][1].toLocaleString()}</TableCell>
          </TableRow>
          <TableRow>
            <TableCell><strong>Actual: Default</strong></TableCell>
            <TableCell align="center" sx={{ bgcolor: '#ffebee' }}>{matrix[1][0].toLocaleString()}</TableCell>
            <TableCell align="center" sx={{ bgcolor: '#e8f5e9' }}>{matrix[1][1].toLocaleString()}</TableCell>
          </TableRow>
        </TableBody>
      </Table>
    );
  };

  if (loading) {
    return <LoadingSpinner message="Loading model insights..." />;
  }

  if (error) {
    return <ErrorMessage message={error} />;
  }

  const xgboost = performance?.xgboost || {};

  return (
    <Box>
      {/* Page Header */}
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" gutterBottom>
          Model Insights
        </Typography>
        <Typography variant="body1" color="textSecondary">
          Performance metrics and feature analysis for the XGBoost credit scoring model
        </Typography>
      </Box>

      {/* Alert about synthetic data */}
      <Alert severity="info" sx={{ mb: 3 }}>
        <Typography variant="body2">
          <strong>Note:</strong> These metrics are based on synthetic repayment data generated from Lending Club patterns.
          The model achieves perfect scores on this synthetic test set. Real-world performance may vary.
        </Typography>
      </Alert>

      {/* Model Performance Metrics */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              XGBoost Model Performance
            </Typography>
            <Table size="small">
              <TableBody>
                <TableRow>
                  <TableCell><strong>Accuracy</strong></TableCell>
                  <TableCell align="right">
                    <Chip label={formatPercentage(xgboost.accuracy)} color="success" />
                  </TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Precision</strong></TableCell>
                  <TableCell align="right">
                    <Chip label={formatPercentage(xgboost.precision)} color="success" />
                  </TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Recall</strong></TableCell>
                  <TableCell align="right">
                    <Chip label={formatPercentage(xgboost.recall)} color="success" />
                  </TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>F1 Score</strong></TableCell>
                  <TableCell align="right">
                    <Chip label={formatPercentage(xgboost.f1_score)} color="success" />
                  </TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>AUC-ROC</strong></TableCell>
                  <TableCell align="right">
                    <Chip label={xgboost.auc_roc?.toFixed(4) || 'N/A'} color="success" />
                  </TableCell>
                </TableRow>
              </TableBody>
            </Table>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Confusion Matrix
            </Typography>
            <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
              Model predictions vs. actual outcomes
            </Typography>
            {renderConfusionMatrix(xgboost.confusion_matrix)}
            <Box sx={{ mt: 2 }}>
              <Typography variant="caption" color="textSecondary">
                True Negatives: {xgboost.confusion_matrix?.[0][0].toLocaleString()} |
                False Positives: {xgboost.confusion_matrix?.[0][1].toLocaleString()} |
                False Negatives: {xgboost.confusion_matrix?.[1][0].toLocaleString()} |
                True Positives: {xgboost.confusion_matrix?.[1][1].toLocaleString()}
              </Typography>
            </Box>
          </Paper>
        </Grid>
      </Grid>

      {/* Feature Importance */}
      <Grid container spacing={3}>
        <Grid item xs={12}>
          <FeatureImportanceChart data={featureImportance} />
        </Grid>
      </Grid>

      {/* Model Details */}
      <Grid container spacing={3} sx={{ mt: 1 }}>
        <Grid item xs={12}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Model Architecture & Training
            </Typography>
            <Table size="small">
              <TableBody>
                <TableRow>
                  <TableCell><strong>Algorithm</strong></TableCell>
                  <TableCell>XGBoost (Extreme Gradient Boosting)</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Training Data</strong></TableCell>
                  <TableCell>39,995 beneficiaries with synthetic repayment patterns</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Features</strong></TableCell>
                  <TableCell>{featureImportance?.total_features || 56} features (demographics, income, loan details, payment history)</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Test Set Size</strong></TableCell>
                  <TableCell>7,999 samples (20% of dataset)</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Default Rate</strong></TableCell>
                  <TableCell>10.48% in training data</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Credit Score Range</strong></TableCell>
                  <TableCell>300-850 (FICO-style scoring)</TableCell>
                </TableRow>
                <TableRow>
                  <TableCell><strong>Explainability</strong></TableCell>
                  <TableCell>SHAP (SHapley Additive exPlanations) for individual predictions</TableCell>
                </TableRow>
              </TableBody>
            </Table>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default ModelInsightsPage;
