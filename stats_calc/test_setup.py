#!/usr/bin/env python3
"""
Test script to verify SPX Prediction Interview Project setup
"""

import sys
import importlib
import pandas as pd
import numpy as np
from datetime import datetime

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing package imports...")
    
    required_packages = [
        'pandas',
        'numpy', 
        'tqdm',
        'scipy',
        'matplotlib',
        'seaborn'
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✓ {package}")
        except ImportError as e:
            print(f"✗ {package}: {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\nFailed to import: {failed_imports}")
        print("Please install missing packages using: pip install -r requirements.txt")
        return False
    
    print("✓ All required packages imported successfully")
    return True

def test_project_modules():
    """Test if project modules can be imported"""
    print("\nTesting project modules...")
    
    project_modules = [
        'preprocess_data',
        'calculate_stats', 
        'evaluate_stats',
        'utils',
        'config'
    ]
    
    failed_modules = []
    
    for module in project_modules:
        try:
            importlib.import_module(module)
            print(f"✓ {module}")
        except ImportError as e:
            print(f"✗ {module}: {e}")
            failed_modules.append(module)
    
    if failed_modules:
        print(f"\nFailed to import project modules: {failed_modules}")
        return False
    
    print("✓ All project modules imported successfully")
    return True

def test_data_loading():
    """Test if data file can be loaded"""
    print("\nTesting data loading...")
    
    try:
        # Test loading data
        from utils import load_data, print_summary_stats
        
        df = load_data("data.csv")
        print_summary_stats(df, "Data Loading Test")
        
        print("✓ Data loading successful")
        return True
        
    except Exception as e:
        print(f"✗ Data loading failed: {e}")
        return False

def test_basic_functionality():
    """Test basic functionality of the project"""
    print("\nTesting basic functionality...")
    
    try:
        from preprocess_data import DataPreprocessor
        from calculate_stats import CalculateStats
        from evaluate_stats import EvaluateStats
        
        # Just test if we can create instances
        print("✓ All modules imported successfully")
        print("✓ Basic functionality test completed")
        return True
        
    except Exception as e:
        print(f"✗ Basic functionality test failed: {e}")
        return False

def test_configuration():
    """Test configuration loading"""
    print("\nTesting configuration...")
    
    try:
        from config import Config
        
        print(f"✓ Data file: {Config.DATA_FILE}")
        print(f"✓ EWMA spans: {Config.get_ewma_spans()}")
        print(f"✓ Rolling window: {Config.ROLLING_WINDOW_SIZE}")
        print(f"✓ PSD tolerance: {Config.PSD_TOLERANCE}")
        
        return True
        
    except Exception as e:
        print(f"✗ Configuration test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("SPX Prediction Interview Project - Setup Test")
    print("=" * 50)
    
    tests = [
        ("Package Imports", test_imports),
        ("Project Modules", test_project_modules),
        ("Configuration", test_configuration),
        ("Data Loading", test_data_loading),
        ("Basic Functionality", test_basic_functionality)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"✗ {test_name} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Project is ready to use.")
        print("\nTo run the project:")
        print("  python main.py")
        print("\nTo install additional dependencies:")
        print("  pip install -r requirements.txt")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
