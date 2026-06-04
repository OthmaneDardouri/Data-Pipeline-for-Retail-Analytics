"""
Integration tests for the complete pipeline.
"""

import pytest
import pandas as pd
import tempfile
import os
import sqlite3
from pathlib import Path

from src.pipeline.cleaner import DataCleaner
from src.pipeline.transformer import DataTransformer
from src.pipeline.validator import DataValidator
from src.pipeline.loader import DataLoader
from src.pipeline.aggregator import DataAggregator


class TestPipeline:
    """Integration tests for complete pipeline."""

    @pytest.fixture
    def temp_db(self):
        """Create temporary database."""
        with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as f:
            db_path = f.name
        yield db_path
        if os.path.exists(db_path):
            os.unlink(db_path)

    @pytest.fixture
    def sample_data(self):
        """Create sample data for pipeline testing."""
        return pd.DataFrame({
            'order_id': ['ORD001', 'ORD002', 'ORD003'],
            'order_date': pd.date_range('2024-01-01', periods=3),
            'customer_id': ['CUST001', 'CUST002', 'CUST001'],
            'category': ['Electronics', 'Clothing', 'Electronics'],
            'quantity': [2, 5, 1],
            'unit_price': [100.00, 50.00, 200.00],
            'cost': [60.00, 30.00, 120.00],
            'amount': [200.00, 250.00, 200.00],
            'discount': [0.00, 10.00, 5.00]
        })

    def test_pipeline_clean_transform_load(self, sample_data, temp_db):
        """Test complete pipeline flow."""
        # Create temp CSV
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            sample_data.to_csv(f, index=False)
            temp_csv = f.name
        
        try:
            # Clean
            cleaner = DataCleaner()
            cleaned = cleaner.clean(temp_csv)
            assert len(cleaned) == 3
            
            # Transform
            transformer = DataTransformer()
            transformed = transformer.transform(cleaned)
            assert 'order_id' in transformed.columns
            
            # Load
            loader = DataLoader(temp_db)
            loader.load(transformed, 'sales', if_exists='replace')
            
            # Verify in database
            result = loader.execute_query("SELECT COUNT(*) as count FROM sales")
            assert result['count'][0] == 3
            
        finally:
            os.unlink(temp_csv)

    def test_pipeline_validation(self, sample_data):
        """Test validation in pipeline."""
        rules = {
            'sales': {
                'quantity': {'min': 0, 'max': 100},
                'amount': {'min': 0, 'max': 10000}
            }
        }
        
        validator = DataValidator(rules=rules)
        is_valid, results = validator.validate(sample_data, 'sales')
        
        assert is_valid
        assert results['no_nulls']['passed']
        assert results['no_duplicates']['passed']


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
