#!/usr/bin/env python3
"""
Example usage script for SPX Prediction Interview Project
Demonstrates key functionality and different configurations
"""

import pandas as pd
import numpy as np
from datetime import datetime
import time

def example_basic_usage():
    """Basic usage example"""
    print("=" * 60)
    print("BASIC USAGE EXAMPLE")
    print("=" * 60)
    
    try:
        from preprocess_data import DataPreprocessor
        from calculate_stats import CalculateStats
        from evaluate_stats import EvaluateStats
        from config import Config
        from utils import print_summary_stats, save_results
        
        # Load data
        print("1. Loading data...")
        data = pd.read_csv(Config.DATA_FILE)
        print(f"   Loaded {len(data)} rows with {len(data.columns)} columns")
        
        # Preprocess data
        print("\n2. Preprocessing data...")
        preprocessor = DataPreprocessor(data)
        preprocessor.preprocess()
        
        first_valid_index = preprocessor.get_first_valid_index()
        zero_index = preprocessor.get_zero_pct_change_index()
        preprocessed_data = preprocessor.get_preprocessed_data()
        
        print(f"   Data preprocessed successfully")
        print(f"   Date range: {preprocessed_data.index.min()} to {preprocessed_data.index.max()}")
        
        # Calculate statistics
        print("\n3. Calculating statistics...")
        calculator = CalculateStats(preprocessed_data, first_valid_index, zero_index)
        
        # Calculate EWMA variance
        print("   Calculating EWMA variance...")
        ewma_vars = calculator.ewma_variance_df_function(Config.EWMA_SPAN1)
        print(f"   EWMA variance calculated with span {Config.EWMA_SPAN1}")
        
        # Calculate blended variance
        print("   Calculating blended variance...")
        blended_vars = calculator.blend_ewma_variance(
            Config.EWMA_SPAN1, 
            Config.EWMA_WEIGHT, 
            Config.EWMA_SPAN2
        )
        print(f"   Blended variance calculated")
        
        # Calculate rolling covariance for a sample
        print("   Calculating rolling covariance...")
        sample_data = preprocessed_data.iloc[:100, :5]  # First 100 rows, first 5 columns
        sample_covs = calculator.calculate_rolling_covariance_pairwise(Config.ROLLING_WINDOW_SIZE)
        print(f"   Rolling covariance calculated for sample data")
        
        print("\n✓ Basic usage example completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Basic usage example failed: {e}")
        return False

def example_parameter_variation():
    """Example with different parameters"""
    print("\n" + "=" * 60)
    print("PARAMETER VARIATION EXAMPLE")
    print("=" * 60)
    
    try:
        from preprocess_data import DataPreprocessor
        from calculate_stats import CalculateStats
        
        # Load and preprocess data
        data = pd.read_csv("data.csv")
        preprocessor = DataPreprocessor(data)
        preprocessor.preprocess()
        
        first_valid_index = preprocessor.get_first_valid_index()
        zero_index = preprocessor.get_zero_pct_change_index()
        preprocessed_data = preprocessor.get_preprocessed_data()
        
        calculator = CalculateStats(preprocessed_data, first_valid_index, zero_index)
        
        # Test different EWMA spans
        spans = [10, 30, 60, 120]
        print("Testing different EWMA spans:")
        
        for span in spans:
            start_time = time.time()
            ewma_vars = calculator.ewma_variance_df_function(span)
            end_time = time.time()
            
            print(f"   Span {span}: {end_time - start_time:.2f}s")
        
        # Test different rolling windows
        windows = [10, 20, 30, 50]
        print("\nTesting different rolling windows:")
        
        for window in windows:
            start_time = time.time()
            sample_covs = calculator.calculate_rolling_covariance_pairwise(window)
            end_time = time.time()
            
            print(f"   Window {window}: {end_time - start_time:.2f}s")
        
        print("\n✓ Parameter variation example completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Parameter variation example failed: {e}")
        return False

def example_data_analysis():
    """Example of data analysis and insights"""
    print("\n" + "=" * 60)
    print("DATA ANALYSIS EXAMPLE")
    print("=" * 60)
    
    try:
        from utils import load_data, print_summary_stats, safe_numeric_conversion
        
        # Load data
        df = load_data("data.csv")
        
        # Show summary statistics
        print_summary_stats(df, "Full Dataset Analysis")
        
        # Analyze specific instruments
        print("\nAnalyzing specific instruments:")
        
        # Get first few columns for analysis
        analysis_cols = df.columns[:5]
        
        for col in analysis_cols:
            series = safe_numeric_conversion(df[col])
            non_null = series.count()
            if non_null > 0:
                returns = series.pct_change().dropna()
                if len(returns) > 0:
                    print(f"   {col}:")
                    print(f"     Non-null values: {non_null}")
                    print(f"     Mean return: {returns.mean():.6f}")
                    print(f"     Std return: {returns.std():.6f}")
                    print(f"     Min return: {returns.min():.6f}")
                    print(f"     Max return: {returns.max():.6f}")
        
        print("\n✓ Data analysis example completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Data analysis example failed: {e}")
        return False

def example_matrix_validation():
    """Example of matrix validation"""
    print("\n" + "=" * 60)
    print("MATRIX VALIDATION EXAMPLE")
    print("=" * 60)
    
    try:
        from utils import check_matrix_properties
        
        # Create sample matrices for testing
        print("Testing matrix properties:")
        
        # Positive semi-definite matrix
        psd_matrix = np.array([[2, 1], [1, 2]])
        psd_props = check_matrix_properties(psd_matrix)
        print(f"   PSD Matrix:")
        print(f"     Is square: {psd_props['is_square']}")
        print(f"     Is symmetric: {psd_props['is_symmetric']}")
        print(f"     Is PSD: {psd_props['is_psd']}")
        print(f"     Eigenvalues: {psd_props['min_eigenvalue']:.6f} to {psd_props['max_eigenvalue']:.6f}")
        
        # Non-PSD matrix
        non_psd_matrix = np.array([[1, 2], [2, 1]])
        non_psd_props = check_matrix_properties(non_psd_matrix)
        print(f"\n   Non-PSD Matrix:")
        print(f"     Is square: {non_psd_props['is_square']}")
        print(f"     Is symmetric: {non_psd_props['is_symmetric']}")
        print(f"     Is PSD: {non_psd_props['is_psd']}")
        print(f"     Eigenvalues: {non_psd_props['min_eigenvalue']:.6f} to {non_psd_props['max_eigenvalue']:.6f}")
        
        print("\n✓ Matrix validation example completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Matrix validation example failed: {e}")
        return False

def main():
    """Run all examples"""
    print("SPX Prediction Interview Project - Example Usage")
    print("=" * 60)
    
    examples = [
        ("Basic Usage", example_basic_usage),
        ("Parameter Variation", example_parameter_variation),
        ("Data Analysis", example_data_analysis),
        ("Matrix Validation", example_matrix_validation)
    ]
    
    passed = 0
    total = len(examples)
    
    for example_name, example_func in examples:
        try:
            if example_func():
                passed += 1
        except Exception as e:
            print(f"✗ {example_name} failed with exception: {e}")
    
    print("\n" + "=" * 60)
    print(f"Example Results: {passed}/{total} examples completed successfully")
    
    if passed == total:
        print("🎉 All examples completed successfully!")
        print("\nThe project is working correctly and ready for use.")
    else:
        print("❌ Some examples failed. Please check the errors above.")
    
    print("\nNext steps:")
    print("1. Run 'python main.py' to execute the full analysis")
    print("2. Modify parameters in 'config.py' to experiment with different settings")
    print("3. Check the generated output files for results")

if __name__ == "__main__":
    main()
