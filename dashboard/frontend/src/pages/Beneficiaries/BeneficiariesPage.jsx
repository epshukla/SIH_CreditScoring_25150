/**
 * Beneficiaries List Page
 * Search, filter, and view list of beneficiaries
 */

import React, { useState, useEffect } from 'react';
import { Box, Typography, Alert } from '@mui/material';
import { LoadingSpinner, ErrorMessage } from '../../components/common';
import BeneficiariesTable from '../../components/beneficiaries/BeneficiariesTable';
import BeneficiariesFilters from '../../components/beneficiaries/BeneficiariesFilters';
import { getBeneficiaries } from '../../services/api';

const BeneficiariesPage = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [beneficiaries, setBeneficiaries] = useState([]);
  const [totalCount, setTotalCount] = useState(0);
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(20);

  // Filter state
  const [filters, setFilters] = useState({
    search: '',
    creditScoreRange: 'all',
    riskSegment: 'all',
    gender: 'all',
    loanStatus: 'all',
    creditCategory: 'all',
  });

  useEffect(() => {
    loadBeneficiaries();
  }, [page, rowsPerPage]); // Reload when page or rows per page changes

  const loadBeneficiaries = async () => {
    try {
      setLoading(true);
      setError(null);

      // Build query parameters
      const params = {
        page: page + 1, // Backend uses 1-indexed pages
        per_page: rowsPerPage,
      };

      // Add filters to params
      if (filters.search) {
        params.search = filters.search;
      }
      if (filters.riskSegment && filters.riskSegment !== 'all') {
        params.risk_segment = filters.riskSegment;
      }
      if (filters.gender && filters.gender !== 'all') {
        params.gender = filters.gender;
      }
      if (filters.loanStatus && filters.loanStatus !== 'all') {
        params.loan_status = filters.loanStatus;
      }
      if (filters.creditCategory && filters.creditCategory !== 'all') {
        params.credit_category = filters.creditCategory;
      }

      // Add credit score range filter
      if (filters.creditScoreRange && filters.creditScoreRange !== 'all') {
        const scoreRanges = {
          'poor': { min: 300, max: 579 },
          'fair': { min: 580, max: 669 },
          'good': { min: 670, max: 739 },
          'very-good': { min: 740, max: 799 },
          'exceptional': { min: 800, max: 850 },
        };
        const range = scoreRanges[filters.creditScoreRange];
        if (range) {
          params.credit_score_min = range.min;
          params.credit_score_max = range.max;
        }
      }

      const response = await getBeneficiaries(params);
      setBeneficiaries(response.data || []);
      setTotalCount(response.total || 0);
    } catch (err) {
      console.error('Error loading beneficiaries:', err);
      setError('Failed to load beneficiaries. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handlePageChange = (event, newPage) => {
    setPage(newPage);
  };

  const handleRowsPerPageChange = (event) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0); // Reset to first page
  };

  const handleFilterChange = (newFilters) => {
    setFilters(newFilters);
  };

  const handleSearch = () => {
    setPage(0); // Reset to first page when searching
    loadBeneficiaries();
  };

  const handleClearFilters = () => {
    setFilters({
      search: '',
      creditScoreRange: 'all',
      riskSegment: 'all',
      gender: 'all',
      loanStatus: 'all',
      creditCategory: 'all',
    });
    setPage(0);
    // Reload will happen automatically via useEffect
  };

  // Reload when filters are cleared
  useEffect(() => {
    const allFiltersDefault =
      !filters.search &&
      filters.creditScoreRange === 'all' &&
      filters.riskSegment === 'all' &&
      filters.gender === 'all' &&
      filters.loanStatus === 'all' &&
      filters.creditCategory === 'all';

    if (allFiltersDefault && page === 0) {
      loadBeneficiaries();
    }
  }, [filters]);

  if (loading && beneficiaries.length === 0) {
    return <LoadingSpinner message="Loading beneficiaries..." />;
  }

  return (
    <Box>
      {/* Page Header */}
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" gutterBottom>
          Beneficiaries
        </Typography>
        <Typography variant="body1" color="textSecondary">
          Search and filter beneficiaries, view credit scores and loan details
        </Typography>
      </Box>

      {/* Info Alert */}
      <Alert severity="info" sx={{ mb: 3 }}>
        <Typography variant="body2">
          <strong>Total: {totalCount.toLocaleString()}</strong> beneficiaries found.
          Showing {beneficiaries.length} on this page.
        </Typography>
      </Alert>

      {/* Filters */}
      <BeneficiariesFilters
        filters={filters}
        onFilterChange={handleFilterChange}
        onSearch={handleSearch}
        onClear={handleClearFilters}
      />

      {/* Error Message */}
      {error && <ErrorMessage message={error} />}

      {/* Table */}
      {beneficiaries.length > 0 ? (
        <BeneficiariesTable
          data={beneficiaries}
          page={page}
          rowsPerPage={rowsPerPage}
          totalCount={totalCount}
          onPageChange={handlePageChange}
          onRowsPerPageChange={handleRowsPerPageChange}
        />
      ) : (
        !loading && (
          <Alert severity="warning" sx={{ mt: 2 }}>
            No beneficiaries found matching your filters. Try adjusting your search criteria.
          </Alert>
        )
      )}

      {/* Loading Overlay */}
      {loading && beneficiaries.length > 0 && (
        <Box sx={{ mt: 2 }}>
          <LoadingSpinner message="Loading..." />
        </Box>
      )}
    </Box>
  );
};

export default BeneficiariesPage;
