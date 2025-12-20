# SPX Prediction Interview Project

This repository contains a quantitative finance project focused on SPX (S&P 500) prediction using advanced statistical methods including EWMA variance calculations, rolling covariance analysis, and correlation matrix validation.

## Project Overview

The project implements a comprehensive framework for:
- **Data Preprocessing**: Handling financial time series data with missing values and date formatting
- **Statistical Calculations**: EWMA variance, blended variance, and rolling covariance computations
- **Matrix Validation**: Positive Semi-Definite (PSD) property checking for covariance matrices
- **Financial Analysis**: Commodity and index data processing for portfolio risk modeling

## File Structure

```
├── main.py                 # Main execution script
├── preprocess_data.py      # Data preprocessing and cleaning functions
├── calculate_stats.py      # Statistical calculations (EWMA, covariance, etc.)
├── evaluate_stats.py       # Matrix validation and PSD checking
├── config.py               # Configuration management
├── utils.py                # Utility functions
├── test_setup.py           # Setup verification script
├── example_usage.py        # Usage examples and demonstrations
├── requirements.txt        # Python dependencies
├── setup.py                # Package installation script
├── install.sh              # Automated installation script
├── Makefile                # Common project management commands
├── sample_data.csv         # Sample data for testing
├── data.csv                # Input financial data (commodities, indices, currencies)
└── README.md               # This file
```

## Features

### 1. Data Preprocessing (`preprocess_data.py`)
- Date parsing and indexing
- Percentage change calculations
- Handling of leading NaN values
- Column sorting based on first valid data
- Zero value replacement with NaN

### 2. Statistical Calculations (`calculate_stats.py`)
- **EWMA Variance**: Exponential Weighted Moving Average variance with custom spans
- **Blended Variance**: Weighted combination of multiple EWMA variances
- **Rolling Covariance**: Window-based covariance calculations with NaN handling
- **Correlation Matrix Assembly**: Construction of full covariance matrices from variances and covariances

### 3. Matrix Validation (`evaluate_stats.py`)
- Positive Semi-Definite (PSD) property checking
- Eigenvalue validation with tolerance (-1e-8)
- Matrix integrity verification

## Installation

### Quick Start
1. Clone the repository:
```bash
git clone https://github.com/gjunjie/spx-prediction-interview.git
cd spx-prediction-interview
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Test the setup:
```bash
python test_setup.py
```

### Automated Installation
```bash
# Make executable and run
chmod +x install.sh
./install.sh
```

### Using Makefile
```bash
# Show available commands
make help

# Install dependencies
make install

# Run tests
make test

# Run examples
make examples

# Execute project
make run
```

## Usage

### Basic Execution
```bash
python main.py
```

### Configuration
Modify the `Param` class in `main.py` to adjust:
- `data_file`: Input data file path
- `span1`: First EWMA span (default: 30)
- `weight`: Blending weight (default: 0.5)
- `span2`: Second EWMA span (default: 180)
- `window_size`: Rolling covariance window (default: 30)

### Data Format
The input `data.csv` should contain:
- First column: Dates (format: MM/DD/YYYY)
- Subsequent columns: Financial instrument prices (commodities, indices, currencies)
- Missing values can be represented as "#N/A N/A" or NaN

## Data Information

### Available Data Files

#### `sample_data.csv` (Included)
- **Size**: ~100 rows (sample data)
- **Purpose**: Demonstration and testing
- **Usage**: Default configuration for repository testing

#### `data.csv` (Not Included - Required for Full Analysis)
- **Size**: ~4MB (11,241 rows × 49 columns)
- **Date Range**: August 4, 1980 to September 4, 2023
- **Instruments**: 48 financial instruments including:
  - Commodities (BCOM Index, C 1 Comdty, CC1 Comdty, etc.)
  - Indices (RTY1 Index, VG1 Index, XP1 Index, etc.)
  - Currencies (AUDUSD Curncy, CADUSD Curncy, etc.)

### Data Structure
The data files should have the following structure:
```
Dates,BCOM Index,C 1 Comdty,CC1 Comdty,CT1 Comdty,KC1 Comdty,...
8/4/1980,145.5806,1482.375,5992,131.49,502.25,...
8/5/1980,146.8881,1505.6875,6173,131.08,526.62,...
...
```

### Setup Instructions

#### For Testing/Demo (Using Sample Data)
1. The repository includes `sample_data.csv` for basic testing
2. Run: `python test_setup.py` to verify setup
3. Run: `python main.py` for demonstration

#### For Full Analysis (Using Complete Dataset)
1. Obtain the full `data.csv` file (11,241 rows)
2. Place it in the project root directory
3. Update `config.py`:
   ```python
   DATA_FILE = "data.csv"  # Change from sample_data.csv
   ```
4. Run the full analysis: `python main.py`

### Data Quality Notes
- Some instruments have missing values (indicated by "#N/A N/A")
- Missing data is handled by the preprocessing pipeline
- Date format: MM/DD/YYYY
- First column must be "Dates"

### File Size Considerations
The full `data.csv` file (~4MB) is excluded from the Git repository due to GitHub's file size limitations. Users should obtain this file separately for complete analysis.

## Output Files

- `preprocess_data.csv`: Cleaned and processed data
- `blended_vars.csv`: Blended EWMA variance results
- `rolling_cov.csv`: Rolling covariance calculations
- `covariance_data.csv`: Assembled covariance matrices
- `PSD_result.csv`: PSD validation results

## Key Algorithms

### EWMA Variance
```python
alpha = 2.0 / (span + 1.0)
ewma_mean = alpha * x + (1 - alpha) * ewma_mean
ewma_var = alpha * sq_dev + (1 - alpha) * ewma_var
```

### Blended Variance
```python
blended_variance = ewma_variance1 * weight1 + ewma_variance2 * (1 - weight1)
```

### Rolling Covariance
```python
cov = ((x - mean_x) * (y - mean_y)).sum() / len(x)
```

## Notes

1. **Tolerance**: Uses -1e-8 tolerance for eigenvalue checking due to numerical precision in covariance matrices
2. **Performance**: Large datasets may require significant processing time for covariance calculations
3. **Data Quality**: Some matrices may not be PSD due to diagonal element replacement, but this typically doesn't impact practical usage
4. **Memory**: Rolling covariance calculations can generate large output files

## Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations and linear algebra
- **tqdm**: Progress bars for long-running operations
- **scipy**: Additional scientific computing functions
- **matplotlib/seaborn**: Data visualization (optional)
- **jupyter**: Interactive development (optional)

## License

This project is part of a quantitative finance interview process.

## Contributing

This is an interview project repository. For questions or issues, please contact the repository owner.
