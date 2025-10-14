/**
 * API Service Layer
 * Centralized API calls to backend
 */

import axios from 'axios';

const API_BASE_URL = '/api/v1';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000, // 30 seconds
});

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// ==================== OVERVIEW / STATS ====================

export const getOverviewStats = async () => {
  const response = await apiClient.get('/stats');
  return response.data;
};

export const getRiskSegments = async () => {
  const response = await apiClient.get('/risk-segments');
  return response.data;
};

// ==================== BENEFICIARIES ====================

export const getBeneficiaries = async (params = {}) => {
  const response = await apiClient.get('/beneficiaries', { params });
  return response.data;
};

export const getBeneficiaryById = async (id) => {
  const response = await apiClient.get(`/beneficiaries/${id}`);
  return response.data;
};

export const searchBeneficiaries = async (query, filters = {}) => {
  const response = await apiClient.get('/beneficiaries', {
    params: { search: query, ...filters },
  });
  return response.data;
};

// ==================== ANALYTICS ====================

export const getCreditDistribution = async () => {
  const response = await apiClient.get('/analytics/credit-distribution');
  return response.data;
};

export const getCityAnalysis = async () => {
  const response = await apiClient.get('/analytics/city-analysis');
  return response.data;
};

export const getBusinessAnalysis = async () => {
  const response = await apiClient.get('/analytics/business-analysis');
  return response.data;
};

export const getCorrelationMatrix = async () => {
  const response = await apiClient.get('/analytics/correlation');
  return response.data;
};

export const getIncomeDistribution = async () => {
  const response = await apiClient.get('/analytics/income-distribution');
  return response.data;
};

// ==================== MODEL ====================

export const getModelPerformance = async () => {
  const response = await apiClient.get('/model/performance');
  return response.data;
};

export const getFeatureImportance = async () => {
  const response = await apiClient.get('/model/feature-importance');
  return response.data;
};

// ==================== SHAP ====================

export const getShapExplanation = async (beneficiaryId) => {
  const response = await apiClient.get(`/shap/${beneficiaryId}`);
  return response.data;
};

// ==================== CREDIT SCORING ====================

export const calculateCreditScore = async (data) => {
  const response = await apiClient.post('/score', data);
  return response.data;
};

export const simulateScore = async (data) => {
  const response = await apiClient.post('/simulate', data);
  return response.data;
};

// ==================== RISK MANAGEMENT ====================

export const getPortfolioRisk = async () => {
  const response = await apiClient.get('/risk/portfolio-risk');
  return response.data;
};

export const getWatchlist = async (params = {}) => {
  const response = await apiClient.get('/risk/watchlist', { params });
  return response.data;
};

// ==================== METADATA ====================

export const getDatasetMetadata = async () => {
  const response = await apiClient.get('/metadata/datasets');
  return response.data;
};

// ==================== HEALTH CHECK ====================

export const healthCheck = async () => {
  const response = await apiClient.get('/health');
  return response.data;
};

export default apiClient;
