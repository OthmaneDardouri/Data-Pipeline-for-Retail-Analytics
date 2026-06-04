"""
Unit tests for DataTransformer class.
"""

import pytest
import pandas as pd
from src.pipeline.transformer import DataTransformer


class TestDataTransformer:
    """Test suite for DataTransformer."""

    @pytest.fixture
    def transformer(self):
        """Create a DataTransformer instance."""
        return DataTransformer()

    def test_normalize_columns(self, transformer):
        """Test column name normalization."""
        df = pd.DataFrame({
            'Order ID': [1, 2],
            'Customer Name': ['Alice', 'Bob'],
            'Unit-Price': [100, 200]
        })
        result = transformer._normalize_columns(df)
        
        assert 'order_id' in result.columns
        assert 'customer_name' in result.columns
        assert 'unit_price' in result.columns

    def test_create_revenue_feature(self, transformer):
        """Test revenue feature creation."""
        df = pd.DataFrame({
            'quantity': [5, 10, 3],
            'unit_price': [100, 50, 200]
        })
        result = transformer._create_derived_features(df)
        
        assert 'revenue' in result.columns
        assert result['revenue'].iloc[0] == 500
        assert result['revenue'].iloc[1] == 500

    def test_create_profit_features(self, transformer):
        """Test profit feature creation."""
        df = pd.DataFrame({
            'revenue': [1000, 2000, 500],
            'cost': [600, 1200, 300]
        })
        result = transformer._create_derived_features(df)
        
        assert 'profit' in result.columns
        assert 'profit_margin' in result.columns
        assert result['profit'].iloc[0] == 400

    def test_format_currency_columns(self, transformer):
        """Test currency column rounding."""
        df = pd.DataFrame({
            'price': [10.12345, 20.98765],
            'cost': [5.11111, 8.99999]
        })
        result = transformer._format_data(df)
        
        assert result['price'].iloc[0] == 10.12
        assert result['price'].iloc[1] == 20.99


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
