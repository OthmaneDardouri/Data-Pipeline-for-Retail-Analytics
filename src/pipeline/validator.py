import pandas as pd
import logging
from typing import List, Dict, Tuple, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataValidator:
    """Validates data quality and business rules."""

    def __init__(self, rules: Optional[Dict] = None):
        self.rules = rules or {}
        self.validation_results = {}

    def validate(self, df: pd.DataFrame, table_name: str = 'default') -> Tuple[bool, Dict]:
        """
        Run comprehensive validation on DataFrame.
        
        Args:
            df: DataFrame to validate
            table_name: Name of the table for rule lookup
            
        Returns:
            Tuple of (is_valid, results_dict)
        """
        logger.info(f"Starting validation for {table_name}")
        self.validation_results = {}
        
        # Basic checks
        self._check_no_nulls(df)
        self._check_no_duplicates(df)
        
        # Column-specific validations
        self._validate_numeric_ranges(df, table_name)
        
        # Summary
        is_valid = all(v['passed'] for v in self.validation_results.values())
        
        if is_valid:
            logger.info(f"✓ Validation passed for {table_name}")
        else:
            logger.warning(f"✗ Validation failed for {table_name}")
            for check, result in self.validation_results.items():
                if not result['passed']:
                    logger.warning(f"  - {check}: {result.get('message', 'Failed')}")
        
        return is_valid, self.validation_results

    def _check_no_nulls(self, df: pd.DataFrame) -> None:
        """Check for null values."""
        null_counts = df.isnull().sum()
        has_nulls = null_counts.sum() > 0
        
        self.validation_results['no_nulls'] = {
            'passed': not has_nulls,
            'null_count': int(null_counts.sum()),
            'columns_with_nulls': null_counts[null_counts > 0].to_dict()
        }

    def _check_no_duplicates(self, df: pd.DataFrame) -> None:
        """Check for duplicate rows."""
        duplicate_count = df.duplicated().sum()
        has_duplicates = duplicate_count > 0
        
        self.validation_results['no_duplicates'] = {
            'passed': not has_duplicates,
            'duplicate_count': int(duplicate_count)
        }

    def _validate_numeric_ranges(self, df: pd.DataFrame, table_name: str) -> None:
        """Validate numeric columns are within expected ranges."""
        if table_name not in self.rules:
            return
        
        rules = self.rules[table_name]
        
        for col, constraints in rules.items():
            if col not in df.columns:
                continue
            
            if not pd.api.types.is_numeric_dtype(df[col]):
                continue
            
            min_val = constraints.get('min')
            max_val = constraints.get('max')
            
            violations = 0
            if min_val is not None:
                violations += (df[col] < min_val).sum()
            if max_val is not None:
                violations += (df[col] > max_val).sum()
            
            passed = violations == 0
            
            self.validation_results[f'range_{col}'] = {
                'passed': passed,
                'violations': int(violations),
                'constraints': constraints
            }
            
            if not passed:
                logger.warning(f"Column {col} has {violations} values outside range {constraints}")

    def add_rule(self, table: str, column: str, min_val: float = None, max_val: float = None) -> None:
        """Add a validation rule."""
        if table not in self.rules:
            self.rules[table] = {}
        
        self.rules[table][column] = {
            'min': min_val,
            'max': max_val
        }
        logger.info(f"Added rule for {table}.{column}: min={min_val}, max={max_val}")

    def get_validation_report(self) -> str:
        """Generate a text report of validation results."""
        report = "Validation Report\n"
        report += "=" * 50 + "\n"
        
        for check, result in self.validation_results.items():
            status = "✓ PASS" if result['passed'] else "✗ FAIL"
            report += f"{check}: {status}\n"
            
            for key, value in result.items():
                if key != 'passed':
                    report += f"  {key}: {value}\n"
        
        return report
