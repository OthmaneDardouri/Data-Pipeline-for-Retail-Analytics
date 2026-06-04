import pytest
import pandas as pd
from src.pipeline.cleaner import DataCleaner


class TestDataCleaner:
    """Test suite for DataCleaner."""

    @pytest.fixture
    def sample_data(self):
        """Create sample data for testing."""
        return pd.DataFrame({
            'name': ['Alice', 'Bob', 'Charlie', 'Alice'],
            'age': [25, 30, None, 25],
            'salary': [50000, 60000, 70000, 50000],
            'department': ['Sales', 'IT', 'HR', 'Sales']
        })

    def test_remove_duplicates(self, sample_data):
        """Test duplicate removal."""
        cleaner = DataCleaner()
        result = cleaner._remove_duplicates(sample_data)
        assert len(result) == 3  # Should remove 1 duplicate

    def test_handle_missing_values(self, sample_data):
        """Test missing value handling."""
        cleaner = DataCleaner()
        result = cleaner._handle_missing_values(sample_data)
        assert result['age'].isnull().sum() == 0

    def test_normalize_columns(self, sample_data):
        """Test column normalization."""
        from src.pipeline.transformer import DataTransformer
        transformer = DataTransformer()
        result = transformer._normalize_columns(sample_data)
        assert all(col.islower() for col in result.columns)


class TestDataTransformer:
    """Test suite for DataTransformer."""

    @pytest.fixture
    def sample_data(self):
        """Create sample data for testing."""
        return pd.DataFrame({
            'Order ID': ['ORD001', 'ORD002'],
            'Quantity': [5, 10],
            'Unit Price': [100, 50],
            'Cost': [300, 400],
        })

    def test_normalize_columns(self, sample_data):
        """Test column name normalization."""
        from src.pipeline.transformer import DataTransformer
        transformer = DataTransformer()
        result = transformer._normalize_columns(sample_data)
        assert 'order_id' in result.columns
        assert 'unit_price' in result.columns

    def test_create_derived_features(self, sample_data):
        """Test derived feature creation."""
        from src.pipeline.transformer import DataTransformer
        transformer = DataTransformer()
        # Normalize columns first since revenue feature requires normalized names
        normalized = transformer._normalize_columns(sample_data)
        result = transformer._create_derived_features(normalized)
        assert 'revenue' in result.columns


class TestDataValidator:
    """Test suite for DataValidator."""

    @pytest.fixture
    def sample_data(self):
        """Create sample data for testing."""
        return pd.DataFrame({
            'sales_amount': [100, 200, 50],
            'quantity': [1, 2, 1],
            'category': ['A', 'B', 'C']
        })

    def test_check_no_nulls(self, sample_data):
        """Test null value checking."""
        from src.pipeline.validator import DataValidator
        validator = DataValidator()
        validator._check_no_nulls(sample_data)
        assert validator.validation_results['no_nulls']['passed']

    def test_check_no_duplicates(self, sample_data):
        """Test duplicate checking."""
        from src.pipeline.validator import DataValidator
        validator = DataValidator()
        validator._check_no_duplicates(sample_data)
        assert validator.validation_results['no_duplicates']['passed']

    def test_validate_numeric_ranges(self, sample_data):
        """Test numeric range validation."""
        from src.pipeline.validator import DataValidator
        rules = {
            'sales': {
                'sales_amount': {'min': 0, 'max': 1000}
            }
        }
        validator = DataValidator(rules=rules)
        validator._validate_numeric_ranges(sample_data, 'sales')
        assert validator.validation_results['range_sales_amount']['passed']
