"""
Utility functions for SPX Prediction Interview Project
"""

import pandas as pd
import numpy as np
import logging
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Union
import os

def setup_logging(log_level: str = "INFO", log_file: str = "spx_prediction.log"):
    """Setup logging configuration"""
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def validate_dataframe(df: pd.DataFrame, required_columns: List[str] = None) -> bool:
    """Validate DataFrame structure and data types"""
    if df.empty:
        logging.error("DataFrame is empty")
        return False
    
    if required_columns:
        missing_cols = set(required_columns) - set(df.columns)
        if missing_cols:
            logging.error(f"Missing required columns: {missing_cols}")
            return False
    
    return True

def safe_numeric_conversion(series: pd.Series) -> pd.Series:
    """Safely convert series to numeric, handling common financial data issues"""
    # Replace common financial data placeholders
    series = series.replace(['#N/A N/A', '#N/A', 'N/A', ''], np.nan)
    
    # Convert to numeric, coercing errors to NaN
    numeric_series = pd.to_numeric(series, errors='coerce')
    
    return numeric_series

def calculate_returns(prices: pd.Series, method: str = 'pct_change') -> pd.Series:
    """Calculate returns from price series"""
    if method == 'pct_change':
        return prices.pct_change()
    elif method == 'log':
        return np.log(prices / prices.shift(1))
    else:
        raise ValueError(f"Unknown return method: {method}")

def check_matrix_properties(matrix: np.ndarray, tolerance: float = -1e-8) -> Dict[str, bool]:
    """Check various matrix properties"""
    results = {}
    
    # Check if square
    results['is_square'] = matrix.shape[0] == matrix.shape[1]
    
    if not results['is_square']:
        return results
    
    # Check if symmetric
    results['is_symmetric'] = np.allclose(matrix, matrix.T, atol=1e-10)
    
    # Check if positive semi-definite
    try:
        eigenvalues = np.linalg.eigvals(matrix)
        results['is_psd'] = np.all(eigenvalues >= tolerance)
        results['min_eigenvalue'] = np.min(eigenvalues)
        results['max_eigenvalue'] = np.max(eigenvalues)
    except np.linalg.LinAlgError:
        results['is_psd'] = False
        results['eigenvalue_error'] = True
    
    return results

def create_output_directory(output_dir: str = "output") -> str:
    """Create output directory if it doesn't exist"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        logging.info(f"Created output directory: {output_dir}")
    return output_dir

def save_results(data: Union[pd.DataFrame, pd.Series], filename: str, 
                output_dir: str = "output", format: str = "csv") -> str:
    """Save results to file with proper formatting"""
    create_output_directory(output_dir)
    filepath = os.path.join(output_dir, filename)
    
    if format.lower() == "csv":
        data.to_csv(filepath)
    elif format.lower() == "excel":
        data.to_excel(filepath, engine='openpyxl')
    elif format.lower() == "pickle":
        data.to_pickle(filepath)
    else:
        raise ValueError(f"Unsupported format: {format}")
    
    logging.info(f"Saved results to: {filepath}")
    return filepath

def load_data(filepath: str, date_column: str = "Dates", 
              date_format: str = "%m/%d/%Y") -> pd.DataFrame:
    """Load and preprocess data file"""
    try:
        df = pd.read_csv(filepath)
        
        # Convert date column
        if date_column in df.columns:
            df[date_column] = pd.to_datetime(df[date_column], format=date_format)
            df.set_index(date_column, inplace=True)
        
        logging.info(f"Loaded data from {filepath}: {df.shape}")
        return df
        
    except Exception as e:
        logging.error(f"Error loading data from {filepath}: {e}")
        raise

def print_summary_stats(df: pd.DataFrame, title: str = "Data Summary"):
    """Print summary statistics for DataFrame"""
    print(f"\n{title}")
    print("=" * 50)
    print(f"Shape: {df.shape}")
    print(f"Date range: {df.index.min()} to {df.index.max()}")
    print(f"Columns: {len(df.columns)}")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Show first few columns with non-null counts
    print("\nColumn info:")
    for col in df.columns[:10]:  # Limit to first 10 columns
        non_null = df[col].count()
        null_pct = (len(df) - non_null) / len(df) * 100
        print(f"  {col}: {non_null} non-null ({null_pct:.1f}% null)")
    
    if len(df.columns) > 10:
        print(f"  ... and {len(df.columns) - 10} more columns")

def apply_date_filters(df: pd.DataFrame, filters: Dict) -> pd.DataFrame:
    """Apply date-based filters to remove problematic data periods"""
    filtered_df = df.copy()
    
    for instrument, filter_info in filters.items():
        if instrument in filtered_df.columns:
            if isinstance(filter_info, dict):
                # Single date range
                start_date = pd.to_datetime(filter_info['start'])
                end_date = pd.to_datetime(filter_info['end'])
                mask = (filtered_df.index >= start_date) & (filtered_df.index <= end_date)
                filtered_df.loc[mask, instrument] = np.nan
                
            elif isinstance(filter_info, list):
                # Multiple date ranges
                for date_range in filter_info:
                    start_date = pd.to_datetime(date_range['start'])
                    end_date = pd.to_datetime(date_range['end'])
                    mask = (filtered_df.index >= start_date) & (filtered_df.index <= end_date)
                    filtered_df.loc[mask, instrument] = np.nan
    
    return filtered_df
