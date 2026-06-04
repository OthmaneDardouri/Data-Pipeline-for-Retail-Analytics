import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

# Database
DATABASE_PATH = os.getenv('DATABASE_PATH', str(BASE_DIR / 'retail_analytics.db'))

# Data paths
RAW_DATA_DIR = BASE_DIR / 'data' / 'raw'
PROCESSED_DATA_DIR = BASE_DIR / 'data' / 'processed'
SAMPLE_DATA_DIR = BASE_DIR / 'data' / 'sample'

# Ensure directories exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
SAMPLE_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Data cleaning config
CLEANING_CONFIG = {
    'null_threshold': 0.5,  # Drop columns with >50% nulls
    'duplicate_subset': None,  # None = check all columns
    'drop_na': True,
}

# Validation rules
VALIDATION_RULES = {
    'sales': {
        'amount': {'min': 0, 'max': 1000000},
        'quantity': {'min': 0, 'max': 10000},
        'discount': {'min': 0, 'max': 100},
    },
    'products': {
        'price': {'min': 0, 'max': 1000000},
    },
}

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
