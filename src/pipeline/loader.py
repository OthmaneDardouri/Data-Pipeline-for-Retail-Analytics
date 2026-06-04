import pandas as pd
import sqlite3
import logging
from pathlib import Path
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """Handles loading data into database."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self._create_connection()

    def _create_connection(self) -> None:
        """Create database connection and initialize schema."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        logger.info(f"Database connection: {self.db_path}")

    def load(self, df: pd.DataFrame, table_name: str, if_exists: str = 'append') -> None:
        """
        Load DataFrame into database table.
        
        Args:
            df: DataFrame to load
            table_name: Target table name
            if_exists: {'fail', 'replace', 'append'}
        """
        try:
            conn = sqlite3.connect(self.db_path)
            df.to_sql(table_name, conn, if_exists=if_exists, index=False)
            conn.close()
            
            logger.info(f"Loaded {len(df)} rows into {table_name} table")
        except Exception as e:
            logger.error(f"Error loading data into {table_name}: {str(e)}")
            raise

    def create_table(self, table_name: str, schema: str) -> None:
        """
        Create table with custom schema.
        
        Args:
            table_name: Name of table to create
            schema: SQL CREATE TABLE statement
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(schema)
            conn.commit()
            conn.close()
            
            logger.info(f"Created table: {table_name}")
        except Exception as e:
            logger.error(f"Error creating table {table_name}: {str(e)}")
            raise

    def execute_query(self, query: str) -> pd.DataFrame:
        """Execute SQL query and return results."""
        try:
            conn = sqlite3.connect(self.db_path)
            result = pd.read_sql_query(query, conn)
            conn.close()
            return result
        except Exception as e:
            logger.error(f"Error executing query: {str(e)}")
            raise

    def get_table_info(self, table_name: str) -> pd.DataFrame:
        """Get column information for a table."""
        query = f"PRAGMA table_info({table_name})"
        return self.execute_query(query)

    def backup_database(self, backup_path: str) -> None:
        """Create backup of database."""
        try:
            import shutil
            shutil.copy(self.db_path, backup_path)
            logger.info(f"Database backed up to {backup_path}")
        except Exception as e:
            logger.error(f"Error backing up database: {str(e)}")
            raise
