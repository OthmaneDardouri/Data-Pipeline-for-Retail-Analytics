"""
Unit tests for DataValidator class.
"""

import pytest
import pandas as pd
from src.pipeline.validator import DataValidator


class TestDataValidator:
    """Test suite for DataValidator."""

    @pytest.fixture
    def validator(self):
        """Create a DataValidator instance."""
        return DataValidator()

    def test_check_no_nulls_pass(self, validator):
        """Test null checking when no nulls present."""
        df = pd.DataFrame({
            'col1': [1, 2, 3],
            'col2': ['a', 'b', 'c']
        })
        validator._check_no_nulls(df)
        assert validator.validation_results['no_nulls']['passed']

    def test_check_no_nulls_fail(self, validator):
        """Test null checking when nulls present."""
        df = pd.DataFrame({
            'col1': [1, None, 3],
            'col2': ['a', 'b', 'c']
        })
        validator._check_no_nulls(df)
        assert not validator.validation_results['no_nulls']['passed']
        assert validator.validation_results['no_nulls']['null_count'] == 1

    def test_check_no_duplicates_pass(self, validator):
        """Test duplicate checking when no duplicates present."""
        df = pd.DataFrame({
            'id': [1, 2, 3],
            'value': [100, 200, 300]
        })
        validator._check_no_duplicates(df)
        assert validator.validation_results['no_duplicates']['passed']

    def test_check_no_duplicates_fail(self, validator):
        """Test duplicate checking when duplicates present."""
        df = pd.DataFrame({
            'id': [1, 2, 1],
            'value': [100, 200, 100]
        })
        validator._check_no_duplicates(df)
        assert not validator.validation_results['no_duplicates']['passed']
        assert validator.validation_results['no_duplicates']['duplicate_count'] == 1

    def test_validate_numeric_ranges(self, validator):
        """Test numeric range validation."""
        df = pd.DataFrame({
            'amount': [100, 200, 300],
            'quantity': [1, 2, 3]
        })
        rules = {
            'sales': {
                'amount': {'min': 0, 'max': 1000},
                'quantity': {'min': 0, 'max': 10}
            }
        }
        validator = DataValidator(rules=rules)
        validator._validate_numeric_ranges(df, 'sales')
        
        assert validator.validation_results['range_amount']['passed']
        assert validator.validation_results['range_quantity']['passed']

    def test_add_rule(self, validator):
        """Test adding validation rules."""
        validator.add_rule('sales', 'amount', min_val=0, max_val=10000)
        assert 'sales' in validator.rules
        assert 'amount' in validator.rules['sales']


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
