#!/usr/bin/env python3
"""
Main entry point for the retail analytics data pipeline.
"""

import logging
import sys
from pathlib import Path

from src.config import DATABASE_PATH, CLEANING_CONFIG, VALIDATION_RULES, RAW_DATA_DIR
from src.pipeline.cleaner import DataCleaner
from src.pipeline.transformer import DataTransformer
from src.pipeline.validator import DataValidator
from src.pipeline.loader import DataLoader
from src.pipeline.aggregator import DataAggregator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Execute the full data pipeline."""
    logger.info("=" * 60)
    logger.info("Starting Retail Analytics Data Pipeline")
    logger.info("=" * 60)
    
    try:
        # Step 1: Clean data
        logger.info("\n[STEP 1] Data Cleaning")
        cleaner = DataCleaner(config=CLEANING_CONFIG)
        
        # Look for sample data
        sample_files = list(RAW_DATA_DIR.glob('*.csv'))
        if not sample_files:
            logger.warning("No CSV files found in data/raw/. Creating sample data...")
            create_sample_data()
            sample_files = list(RAW_DATA_DIR.glob('*.csv'))
        
        clean_data = None
        for csv_file in sample_files:
            logger.info(f"\nProcessing: {csv_file.name}")
            clean_data = cleaner.clean(str(csv_file))
            
            # Step 2: Transform data
            logger.info("\n[STEP 2] Data Transformation")
            transformer = DataTransformer()
            transformed_data = transformer.transform(clean_data)
            
            # Step 3: Validate data
            logger.info("\n[STEP 3] Data Validation")
            validator = DataValidator(rules=VALIDATION_RULES)
            is_valid, validation_results = validator.validate(
                transformed_data,
                table_name=csv_file.stem
            )
            
            if not is_valid:
                logger.warning("\nValidation Report:")
                logger.warning(validator.get_validation_report())
            
            # Step 4: Load data
            logger.info("\n[STEP 4] Data Loading")
            loader = DataLoader(DATABASE_PATH)
            loader.load(transformed_data, table_name='sales', if_exists='replace')
        
        # Step 5: Generate reports
        logger.info("\n[STEP 5] Generating Reports")
        aggregator = DataAggregator(DATABASE_PATH)
        
        try:
            logger.info("\nGenerating Monthly Sales Report...")
            sales_report = aggregator.generate_monthly_sales_report()
            logger.info(f"\nMonthly Sales Report:\n{sales_report.to_string()}")
        except Exception as e:
            logger.warning(f"Could not generate sales report: {e}")
        
        try:
            logger.info("\nGenerating Category Performance Report...")
            category_report = aggregator.generate_category_performance()
            logger.info(f"\nCategory Performance Report:\n{category_report.to_string()}")
        except Exception as e:
            logger.warning(f"Could not generate category report: {e}")
        
        aggregator.close()
        
        logger.info("\n" + "=" * 60)
        logger.info("✓ Pipeline execution completed successfully!")
        logger.info(f"Database saved to: {DATABASE_PATH}")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.error(f"Pipeline execution failed: {str(e)}", exc_info=True)
        sys.exit(1)


def create_sample_data():
    """Create sample retail data for testing."""
    import pandas as pd
    from datetime import datetime, timedelta
    import random
    
    logger.info("Creating sample sales data...")
    
    # Generate sample sales data
    start_date = datetime(2024, 1, 1)
    dates = [start_date + timedelta(days=x) for x in range(365)]
    
    data = {
        'order_id': [f'ORD{str(i).zfill(5)}' for i in range(1, 101)],
        'order_date': random.choices(dates, k=100),
        'customer_id': [f'CUST{str(i).zfill(4)}' for i in range(1, 101)],
        'product_id': [f'PROD{str(i % 20).zfill(3)}' for i in range(1, 101)],
        'category': random.choices(['Electronics', 'Clothing', 'Home', 'Sports', 'Books'], k=100),
        'quantity': [random.randint(1, 10) for _ in range(100)],
        'unit_price': [round(random.uniform(10, 500), 2) for _ in range(100)],
        'cost': [round(random.uniform(5, 250), 2) for _ in range(100)],
        'discount': [round(random.uniform(0, 20), 2) for _ in range(100)],
        'amount': [round(random.uniform(50, 5000), 2) for _ in range(100)],
    }
    
    df = pd.DataFrame(data)
    
    # Save sample data
    output_file = RAW_DATA_DIR / 'sales_sample.csv'
    df.to_csv(output_file, index=False)
    logger.info(f"Sample data created: {output_file}")
    logger.info(f"Sample contains {len(df)} records")


if __name__ == '__main__':
    main()
