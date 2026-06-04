# Quick Start Guide

## 🚀 Run in 2 Minutes

### Option 1: Direct Python (Fastest)
```bash
cd data-pipeline-retail-analytics
pip install -r requirements.txt
python main.py
```

### Option 2: Docker
```bash
docker-compose up --build
```

## 📊 What You'll Get

After running the pipeline, you'll have:

1. **Cleaned Data**: 
   - Missing values handled
   - Duplicates removed
   - Data types corrected

2. **Transformed Data**:
   - Column names normalized
   - Revenue calculated (quantity × unit_price)
   - Profit margins computed

3. **SQLite Database** (`retail_analytics.db`):
   - All processed data stored
   - Ready for analysis

4. **Reports Generated**:
   - Monthly sales summary
   - Category performance metrics
   - Customer insights

## 🧪 Run Tests
```bash
pytest tests/ -v          # All tests with output
pytest tests/ -q          # Quick results
pytest tests/ --cov=src   # With coverage report
```

## 📝 Sample Data

The pipeline auto-generates sample data in `data/raw/sales_sample.csv`:
- 100 sales transactions
- 5 product categories
- Q1 2024 data
- Realistic pricing and quantities

## 🛠️ Customize Your Data

1. Place your CSV in `data/raw/`
2. Run: `python main.py`
3. Database created: `retail_analytics.db`

Expected CSV columns:
- `order_id`, `order_date`, `customer_id`
- `category`, `quantity`, `unit_price`, `cost`
- `discount`, `amount`

## 📈 Access Results

Query the SQLite database:
```bash
sqlite3 retail_analytics.db
SELECT * FROM sales LIMIT 10;
SELECT * FROM sales WHERE profit_margin > 20;
```

## 🏗️ Architecture

```
Raw Data → Clean → Transform → Validate → Load → Reports
   ↓        ↓        ↓          ↓        ↓       ↓
 CSV    Nulls      Normalize  Quality  SQLite   SQL
        Dupes      Features   Checks   Tables   Queries
```

## ✅ Verify Installation

```bash
# Check dependencies
python -c "import pandas, numpy, sqlalchemy; print('✓ All OK')"

# Run quick test
python -m pytest tests/test_cleaner.py -q

# Run full pipeline
python main.py
```

## 🐛 Troubleshooting

**Issue**: `ModuleNotFoundError`
```bash
pip install -r requirements.txt --upgrade
```

**Issue**: SQLite database locked
```bash
rm retail_analytics.db
python main.py
```

**Issue**: CSV not found
```bash
# Ensure CSV is in data/raw/
ls -la data/raw/
```

## 📖 Learn More

- `README.md` - Full documentation
- `CONTRIBUTING.md` - Development guide
- `DEPLOYMENT.md` - Production deployment
- `src/pipeline/*.py` - Source code with docstrings

## 🎯 Next Steps

1. ✅ Run the pipeline: `python main.py`
2. ✅ Check results: `ls data/processed/`
3. ✅ Explore database: `sqlite3 retail_analytics.db`
4. ✅ Run tests: `pytest tests/ -v`
5. ✅ Deploy with Docker: `docker-compose up`

---

**Status**: Ready to use! 🎉
