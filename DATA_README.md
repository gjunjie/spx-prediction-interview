# Data Information

## Overview
This project requires financial time series data containing commodity prices, indices, and currency data.

## Files

### `sample_data.csv` (Included)
- **Size**: ~100 rows (sample data)
- **Purpose**: Demonstration and testing
- **Usage**: Default configuration for repository testing

### `data.csv` (Not Included - Required for Full Analysis)
- **Size**: ~4MB (11,241 rows × 49 columns)
- **Date Range**: August 4, 1980 to September 4, 2023
- **Instruments**: 48 financial instruments including:
  - Commodities (BCOM Index, C 1 Comdty, CC1 Comdty, etc.)
  - Indices (RTY1 Index, VG1 Index, XP1 Index, etc.)
  - Currencies (AUDUSD Curncy, CADUSD Curncy, etc.)

## Data Structure
The data files should have the following structure:
```
Dates,BCOM Index,C 1 Comdty,CC1 Comdty,CT1 Comdty,KC1 Comdty,...
8/4/1980,145.5806,1482.375,5992,131.49,502.25,...
8/5/1980,146.8881,1505.6875,6173,131.08,526.62,...
...
```

## Setup Instructions

### For Testing/Demo (Using Sample Data)
1. The repository includes `sample_data.csv` for basic testing
2. Run: `python test_setup.py` to verify setup
3. Run: `python main.py` for demonstration

### For Full Analysis (Using Complete Dataset)
1. Obtain the full `data.csv` file (11,241 rows)
2. Place it in the project root directory
3. Update `config.py`:
   ```python
   DATA_FILE = "data.csv"  # Change from sample_data.csv
   ```
4. Run the full analysis: `python main.py`

## Data Quality Notes
- Some instruments have missing values (indicated by "#N/A N/A")
- Missing data is handled by the preprocessing pipeline
- Date format: MM/DD/YYYY
- First column must be "Dates"

## File Size Considerations
The full `data.csv` file (~4MB) is excluded from the Git repository due to GitHub's file size limitations. Users should obtain this file separately for complete analysis.

## Data Sources
This appears to be financial market data from Bloomberg or similar financial data providers, containing:
- Commodity futures prices
- Stock index values
- Currency exchange rates
- Various financial instruments

For questions about data sourcing, please contact the project maintainer.
