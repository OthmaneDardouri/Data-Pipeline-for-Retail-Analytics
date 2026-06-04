import pandas as pd
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataTransformer:
    """Handles data transformation and normalization."""

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Transform raw data into analysis-ready format.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Transformed DataFrame
        """
        logger.info("Starting data transformation")
        df = df.copy()
        
        # Normalize column names
        df = self._normalize_columns(df)
        
        # Create derived features
        df = self._create_derived_features(df)
        
        # Ensure consistent formats
        df = self._format_data(df)
        
        logger.info("Data transformation completed")
        return df

    def _normalize_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normalize column names to lowercase with underscores."""
        df.columns = (df.columns
                      .str.lower()
                      .str.replace(' ', '_')
                      .str.replace('-', '_')
                      .str.replace('[^a-z0-9_]', '', regex=True))
        
        logger.info(f"Normalized columns: {list(df.columns)}")
        return df

    def _create_derived_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create derived features for analysis."""
        # Create revenue column if amount and quantity exist
        if 'quantity' in df.columns and 'unit_price' in df.columns:
            df['revenue'] = df['quantity'] * df['unit_price']
            logger.info("Created revenue feature")
        
        # Create profit if revenue and cost exist
        if 'revenue' in df.columns and 'cost' in df.columns:
            df['profit'] = df['revenue'] - df['cost']
            df['profit_margin'] = (df['profit'] / df['revenue'] * 100).fillna(0)
            logger.info("Created profit features")
        
        # Create date features if date column exists
        date_cols = [col for col in df.columns if 'date' in col.lower()]
        for col in date_cols:
            if pd.api.types.is_datetime64_any_dtype(df[col]):
                df[f'{col}_year'] = df[col].dt.year
                df[f'{col}_month'] = df[col].dt.month
                df[f'{col}_day'] = df[col].dt.day
                df[f'{col}_dayofweek'] = df[col].dt.dayofweek
                logger.info(f"Created date features from {col}")
        
        return df

    def _format_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Ensure consistent data formatting."""
        # Round numeric columns to 2 decimal places (currency)
        numeric_cols = df.select_dtypes(include=['float64']).columns
        for col in numeric_cols:
            if any(keyword in col.lower() for keyword in ['price', 'amount', 'cost', 'revenue', 'profit']):
                df[col] = df[col].round(2)
        
        # Ensure string columns are properly typed
        string_cols = df.select_dtypes(include=['object']).columns
        for col in string_cols:
            df[col] = df[col].astype(str).str.strip()
        
        logger.info("Data formatting completed")
        return df

    def add_time_dimension(self, df: pd.DataFrame, date_column: str = 'order_date') -> pd.DataFrame:
        """Add comprehensive time dimensions."""
        if date_column not in df.columns:
            logger.warning(f"Date column {date_column} not found")
            return df
        
        df[date_column] = pd.to_datetime(df[date_column])
        df['year'] = df[date_column].dt.year
        df['quarter'] = df[date_column].dt.quarter
        df['month'] = df[date_column].dt.month
        df['week'] = df[date_column].dt.isocalendar().week
        df['day_of_week'] = df[date_column].dt.day_name()
        
        logger.info(f"Added time dimensions for {date_column}")
        return df
