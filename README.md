# Data Pipeline for Retail Analytics

A production-ready end-to-end data pipeline for large structured retail datasets with cleaning, transformation, validation, and loading capabilities.

## Features

- **Data Cleaning**: Handle missing values, duplicates, and data type conversions
- **Transformation**: Convert raw data into analysis-ready formats
- **Validation**: Comprehensive quality checks and data validation rules
- **SQL Aggregation**: Generate insights through SQL-based aggregations
- **Docker Support**: Consistent execution across environments
- **Comprehensive Testing**: Unit and integration tests included

## Architecture

```
data-pipeline/
├── src/
│   ├── pipeline/
│   │   ├── cleaner.py          # Data cleaning logic
│   │   ├── transformer.py       # Data transformation
│   │   ├── validator.py         # Validation rules
│   │   ├── loader.py            # Database loading
│   │   └── aggregator.py        # SQL-based aggregation
│   ├── db/
│   │   └── schema.sql           # Database schema
│   └── config.py                # Configuration
├── tests/
│   ├── test_cleaner.py
│   ├── test_transformer.py
│   ├── test_validator.py
│   └── test_pipeline.py
├── data/
│   ├── raw/                     # Raw input data
│   ├── processed/               # Processed data
│   └── sample/                  # Sample datasets
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── main.py                      # Entry point
```

## Quick Start

### Prerequisites
- Python 3.9+
- Docker & Docker Compose
- SQLite (included with Python)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/data-pipeline-retail-analytics.git
cd data-pipeline-retail-analytics
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Pipeline

**Option 1: Direct Python**
```bash
python main.py
```

**Option 2: Docker**
```bash
docker-compose up --build
```

### Running Tests

```bash
pytest tests/ -v
```

## Usage Example

```python
from src.pipeline.cleaner import DataCleaner
from src.pipeline.transformer import DataTransformer
from src.pipeline.loader import DataLoader

# Clean data
cleaner = DataCleaner()
clean_data = cleaner.clean('data/raw/sales.csv')

# Transform
transformer = DataTransformer()
transformed_data = transformer.transform(clean_data)

# Load to database
loader = DataLoader('retail_analytics.db')
loader.load(transformed_data, 'sales')

# Generate reports
from src.pipeline.aggregator import DataAggregator
aggregator = DataAggregator('retail_analytics.db')
report = aggregator.generate_monthly_sales_report()
```

## Pipeline Workflow

1. **Extract**: Read raw CSV data files
2. **Clean**: Remove null values, duplicates, fix data types
3. **Transform**: Normalize data, create derived fields
4. **Validate**: Run quality checks and assertions
5. **Load**: Insert into SQLite database
6. **Aggregate**: Generate SQL-based reports and insights

## Configuration

Edit `src/config.py` to customize:
- Database path
- Data cleaning thresholds
- Validation rules
- Output directories

## Database Schema

The pipeline creates tables for:
- `sales` - Transaction-level sales data
- `products` - Product information
- `daily_summary` - Aggregated daily metrics
- `category_performance` - Category-level analytics

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_cleaner.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

## Docker

Build and run in container:
```bash
docker build -t retail-pipeline .
docker run -v $(pwd)/data:/app/data retail-pipeline
```

Or use docker-compose:
```bash
docker-compose up
docker-compose logs pipeline
```

## Performance

- Handles datasets with 1M+ rows
- Optimized SQL queries with proper indexing
- Memory-efficient batch processing

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Create Pull Request

## License

MIT License - see LICENSE file for details

## Support

For issues or questions, please open an issue on GitHub.
