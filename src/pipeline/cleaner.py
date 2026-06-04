import pandas as pd
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataCleaner:
    """Handles data cleaning operations."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.null_threshold = self.config.get('null_threshold', 0.5)
        self.duplicate_subset = self.config.get('duplicate_subset', None)
        self.drop_na = self.config.get('drop_na', True)

    def clean(self, filepath: str) -> pd.DataFrame:
        """
        Clean raw data file.
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            Cleaned DataFrame
        """
        logger.info(f"Loading data from {filepath}")
        df = pd.read_csv(filepath)
        
        logger.info(f"Initial shape: {df.shape}")
        
        # Remove columns with too many nulls
        df = self._drop_sparse_columns(df)
        
        # Remove duplicates
        df = self._remove_duplicates(df)
        
        # Handle missing values
        df = self._handle_missing_values(df)
        
        # Fix data types
        df = self._fix_data_types(df)
        
        logger.info(f"Final shape after cleaning: {df.shape}")
        return df

    def _drop_sparse_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Drop columns with null values exceeding threshold."""
        null_ratios = df.isnull().sum() / len(df)
        cols_to_drop = null_ratios[null_ratios > self.null_threshold].index.tolist()
        
        if cols_to_drop:
            logger.info(f"Dropping sparse columns: {cols_to_drop}")
            df = df.drop(columns=cols_to_drop)
        
        return df

    def _remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate rows."""
        initial_len = len(df)
        df = df.drop_duplicates(subset=self.duplicate_subset)
        removed = initial_len - len(df)
        
        if removed > 0:
            logger.info(f"Removed {removed} duplicate rows")
        
        return df

    def _handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values in numeric and categorical columns."""
        numeric_cols = df.select_dtypes(include=['number']).columns
        categorical_cols = df.select_dtypes(include=['object']).columns
        
        # Fill numeric missing with median
        for col in numeric_cols:
            if df[col].isnull().any():
                median_val = df[col].median()
                df[col].fillna(median_val, inplace=True)
                logger.info(f"Filled missing values in {col} with median: {median_val}")
        
        # Fill categorical missing with mode
        for col in categorical_cols:
            if df[col].isnull().any():
                mode_val = df[col].mode()[0] if not df[col].mode().empty else 'Unknown'
                df[col].fillna(mode_val, inplace=True)
                logger.info(f"Filled missing values in {col} with mode: {mode_val}")
        
        if self.drop_na:
            initial_len = len(df)
            df = df.dropna()
            removed = initial_len - len(df)
            if removed > 0:
                logger.info(f"Dropped {removed} rows with remaining null values")
        
        return df

    def _fix_data_types(self, df: pd.DataFrame) -> pd.DataFrame:
        """Infer and fix data types."""
        for col in df.columns:
            # Try to convert to numeric
            if df[col].dtype == 'object':
                try:
                    df[col] = pd.to_numeric(df[col])
                    logger.info(f"Converted {col} to numeric")
                except (ValueError, TypeError):
                    # Try datetime conversion
                    try:
                        df[col] = pd.to_datetime(df[col])
                        logger.info(f"Converted {col} to datetime")
                    except (ValueError, TypeError):
                        pass  # Keep as object
        
        return df
