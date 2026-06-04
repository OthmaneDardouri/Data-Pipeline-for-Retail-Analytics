import pandas as pd
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataAggregator:
    """Handles SQL-based data aggregation and reporting."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        import sqlite3
        self.connection = sqlite3.connect(db_path)

    def execute_query(self, query: str) -> pd.DataFrame:
        """Execute SQL query and return results."""
        try:
            result = pd.read_sql_query(query, self.connection)
            logger.info(f"Query executed successfully, returned {len(result)} rows")
            return result
        except Exception as e:
            logger.error(f"Error executing query: {str(e)}")
            raise

    def generate_monthly_sales_report(self) -> pd.DataFrame:
        """Generate monthly sales summary report."""
        query = """
        SELECT 
            DATE(order_date) as order_month,
            COUNT(DISTINCT order_id) as total_orders,
            SUM(amount) as total_revenue,
            AVG(amount) as avg_order_value,
            COUNT(DISTINCT customer_id) as unique_customers
        FROM sales
        GROUP BY DATE(order_date)
        ORDER BY order_date DESC
        """
        return self.execute_query(query)

    def generate_category_performance(self) -> pd.DataFrame:
        """Generate category-level performance report."""
        query = """
        SELECT 
            category,
            COUNT(*) as product_count,
            SUM(quantity) as total_quantity_sold,
            SUM(revenue) as total_revenue,
            ROUND(AVG(profit_margin), 2) as avg_profit_margin
        FROM sales
        GROUP BY category
        ORDER BY total_revenue DESC
        """
        return self.execute_query(query)

    def generate_customer_metrics(self) -> pd.DataFrame:
        """Generate customer-level metrics."""
        query = """
        SELECT 
            customer_id,
            COUNT(DISTINCT order_id) as order_count,
            SUM(amount) as total_spent,
            ROUND(AVG(amount), 2) as avg_order_value,
            MAX(order_date) as last_order_date
        FROM sales
        GROUP BY customer_id
        ORDER BY total_spent DESC
        """
        return self.execute_query(query)

    def close(self) -> None:
        """Close database connection."""
        self.connection.close()
        logger.info("Database connection closed")
