"""
Unit tests for DataCleaner class.
"""

import pytest
import pandas as pd
import tempfile
import os
from src.pipeline.cleaner import DataCleaner


class TestDataCleaner:
    """Test suite for DataCleaner."""

    @pytest.fixture
    def cleaner(self):
        """Create a DataCleaner instance."""
        return DataCleaner()

    @pytest.fixture
    def sample_csv(self):
        """Create a temporary CSV file for testing."""
        df = pd.DataFrame({
            'name': ['Alice', 'Bob', 'Charlie', 'Alice', 'Diana'],
            'age': [25, 30, None, 25, 35],
            'salary': [50000, 60000, 70000, 50000, 80000],
            'department': ['Sales', 'IT', 'HR', 'Sales', 'Marketing']
        })
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            df.to_csv(f, index=False)
            temp_path = f.name
        
        yield temp_path
        os.unlink(temp_path)

    def test_clean_loads_csv(self, cleaner, sample_csv):
        """Test that clean method loads CSV file."""
        result = cleaner.clean(sample_csv)
        assert isinstance(result, pd.DataFrame)
        assert len(result) > 0

    def test_remove_duplicates(self, cleaner):
        """Test duplicate removal."""
        df = pd.DataFrame({
            'id': [1, 2, 1],
            'value': [100, 200, 100]
        })
        result = cleaner._remove_duplicates(df)
        assert len(result) == 2

    def test_handle_missing_numeric(self, cleaner):
        """Test missing value handling for numeric columns."""
        df = pd.DataFrame({
            'value': [10, None, 30, None, 50]
        })
        result = cleaner._handle_missing_values(df)
        assert not result['value'].isnull().any()

    def test_handle_missing_categorical(self, cleaner):
        """Test missing value handling for categorical columns."""
        df = pd.DataFrame({
            'category': ['A', 'B', None, 'A', 'C']
        })
        result = cleaner._handle_missing_values(df)
        assert not result['category'].isnull().any()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
