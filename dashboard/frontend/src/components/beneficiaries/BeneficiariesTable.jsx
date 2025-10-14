/**
 * Beneficiaries Table Component
 * Displays paginated list of beneficiaries with sorting
 */

import React, { useState } from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TablePagination,
  TableSortLabel,
  Paper,
  IconButton,
  Chip,
} from '@mui/material';
import { Visibility as ViewIcon } from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { CreditScoreBadge, RiskSegmentBadge } from '../common';

const BeneficiariesTable = ({ data, page, rowsPerPage, totalCount, onPageChange, onRowsPerPageChange }) => {
  const navigate = useNavigate();
  const [orderBy, setOrderBy] = useState('Id');
  const [order, setOrder] = useState('asc');

  const handleViewDetails = (beneficiaryId) => {
    navigate(`/beneficiaries/${beneficiaryId}`);
  };

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0,
    }).format(value);
  };

  const getLoanStatusColor = (status) => {
    const colors = {
      'Current': 'info',
      'Fully Paid': 'success',
      'Default': 'error',
    };
    return colors[status] || 'default';
  };

  // Handle sort request
  const handleRequestSort = (property) => {
    const isAsc = orderBy === property && order === 'asc';
    setOrder(isAsc ? 'desc' : 'asc');
    setOrderBy(property);
  };

  // Sort data
  const sortedData = [...data].sort((a, b) => {
    let aValue = a[orderBy];
    let bValue = b[orderBy];

    // Handle null/undefined values
    if (aValue == null) aValue = '';
    if (bValue == null) bValue = '';

    // Convert to lowercase for string comparison
    if (typeof aValue === 'string') aValue = aValue.toLowerCase();
    if (typeof bValue === 'string') bValue = bValue.toLowerCase();

    if (order === 'asc') {
      return aValue < bValue ? -1 : aValue > bValue ? 1 : 0;
    } else {
      return aValue > bValue ? -1 : aValue < bValue ? 1 : 0;
    }
  });

  // Column definitions
  const columns = [
    { id: 'Id', label: 'ID', sortable: true },
    { id: 'age', label: 'Age', sortable: true },
    { id: 'sex', label: 'Gender', sortable: true },
    { id: 'city', label: 'City', sortable: true },
    { id: 'annual_income', label: 'Income', sortable: true },
    { id: 'loan_amount', label: 'Loan Amount', sortable: true },
    { id: 'credit_score', label: 'Credit Score', sortable: true },
    { id: 'risk_segment', label: 'Risk Segment', sortable: true },
    { id: 'loan_status', label: 'Loan Status', sortable: true },
    { id: 'actions', label: 'Actions', sortable: false },
  ];

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow sx={{ backgroundColor: 'primary.light' }}>
              {columns.map((column) => (
                <TableCell key={column.id} sx={{ fontWeight: 'bold' }}>
                  {column.sortable ? (
                    <TableSortLabel
                      active={orderBy === column.id}
                      direction={orderBy === column.id ? order : 'asc'}
                      onClick={() => handleRequestSort(column.id)}
                    >
                      {column.label}
                    </TableSortLabel>
                  ) : (
                    column.label
                  )}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {sortedData.map((beneficiary) => (
              <TableRow
                key={beneficiary.Id}
                hover
                sx={{ '&:hover': { backgroundColor: 'action.hover' } }}
              >
                <TableCell>{beneficiary.Id}</TableCell>
                <TableCell>{beneficiary.age}</TableCell>
                <TableCell>{beneficiary.sex}</TableCell>
                <TableCell>{beneficiary.city || 'N/A'}</TableCell>
                <TableCell>{formatCurrency(beneficiary.annual_income || 0)}</TableCell>
                <TableCell>{formatCurrency(beneficiary.loan_amount || 0)}</TableCell>
                <TableCell>
                  <CreditScoreBadge
                    score={beneficiary.credit_score}
                    showCategory={false}
                    size="small"
                  />
                </TableCell>
                <TableCell>
                  <RiskSegmentBadge
                    segment={beneficiary.risk_segment}
                    size="small"
                  />
                </TableCell>
                <TableCell>
                  <Chip
                    label={beneficiary.loan_status || 'Unknown'}
                    color={getLoanStatusColor(beneficiary.loan_status)}
                    size="small"
                  />
                </TableCell>
                <TableCell>
                  <IconButton
                    size="small"
                    color="primary"
                    onClick={() => handleViewDetails(beneficiary.Id)}
                    title="View Details"
                  >
                    <ViewIcon />
                  </IconButton>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        component="div"
        count={totalCount}
        page={page}
        onPageChange={onPageChange}
        rowsPerPage={rowsPerPage}
        onRowsPerPageChange={onRowsPerPageChange}
        rowsPerPageOptions={[10, 20, 50, 100]}
      />
    </Paper>
  );
};

export default BeneficiariesTable;
