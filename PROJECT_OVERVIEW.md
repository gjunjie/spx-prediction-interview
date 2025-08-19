# SPX Prediction Interview Project - Complete Setup

## 🎯 Project Overview

This repository has been completely set up for the SPX (S&P 500) prediction interview project. The project implements advanced quantitative finance methodologies including EWMA variance calculations, rolling covariance analysis, and correlation matrix validation.

## 🚀 What Has Been Set Up

### 1. **Core Project Files** ✅
- **`main.py`** - Main execution script with full analysis pipeline
- **`preprocess_data.py`** - Data preprocessing and cleaning functions
- **`calculate_stats.py`** - Statistical calculations (EWMA, covariance, etc.)
- **`evaluate_stats.py`** - Matrix validation and PSD checking
- **`test.py`** - Original testing script for pandas functionality

### 2. **New Infrastructure Files** ✅
- **`config.py`** - Centralized configuration management
- **`utils.py`** - Utility functions and helper methods
- **`requirements.txt`** - Python dependencies specification
- **`setup.py`** - Package installation script
- **`README.md`** - Comprehensive project documentation

### 3. **Testing & Examples** ✅
- **`test_setup.py`** - Complete setup verification script
- **`example_usage.py`** - Usage examples and demonstrations
- **`install.sh`** - Automated installation script (Unix/Mac)
- **`Makefile`** - Common project management commands

### 4. **Project Management** ✅
- **`.gitignore`** - Git version control exclusions
- **Documentation** - Complete setup and usage instructions

## 📊 Data Structure

The project works with financial time series data:
- **48 financial instruments** (commodities, indices, currencies)
- **11,241 data points** spanning from 1980-08-04 to 2023-09-04
- **Mixed data quality** with some instruments having missing values
- **Price data** that gets converted to percentage returns

## 🔧 Key Features Implemented

### **Data Preprocessing**
- Date parsing and indexing
- Percentage change calculations
- Handling of leading NaN values
- Column sorting based on first valid data
- Zero value replacement with NaN

### **Statistical Calculations**
- **EWMA Variance**: Exponential Weighted Moving Average with custom spans
- **Blended Variance**: Weighted combination of multiple EWMA variances
- **Rolling Covariance**: Window-based covariance calculations
- **Correlation Matrix Assembly**: Full covariance matrix construction

### **Matrix Validation**
- Positive Semi-Definite (PSD) property checking
- Eigenvalue validation with tolerance (-1e-8)
- Matrix integrity verification

## 🛠️ Installation & Setup

### **Quick Start**
```bash
# 1. Clone the repository
git clone https://github.com/gjunjie/spx-prediction-interview.git
cd spx-prediction-interview

# 2. Install dependencies
pip install -r requirements.txt

# 3. Test the setup
python test_setup.py

# 4. Run examples
python example_usage.py

# 5. Execute main project
python main.py
```

### **Automated Installation**
```bash
# Make executable and run
chmod +x install.sh
./install.sh
```

### **Using Makefile**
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

## 📈 Usage Examples

### **Basic Usage**
```python
from preprocess_data import DataPreprocessor
from calculate_stats import CalculateStats
from config import Config

# Load and preprocess data
data = pd.read_csv(Config.DATA_FILE)
preprocessor = DataPreprocessor(data)
preprocessor.preprocess()

# Calculate statistics
calculator = CalculateStats(preprocessed_data, first_valid_index, zero_index)
ewma_vars = calculator.ewma_variance_df_function(Config.EWMA_SPAN1)
blended_vars = calculator.blend_ewma_variance(Config.EWMA_SPAN1, Config.EWMA_WEIGHT, Config.EWMA_SPAN2)
```

### **Configuration Management**
```python
from config import Config

# Access parameters
span1 = Config.EWMA_SPAN1  # 30
span2 = Config.EWMA_SPAN2  # 180
weight = Config.EWMA_WEIGHT  # 0.5
window_size = Config.ROLLING_WINDOW_SIZE  # 30
```

## 🧪 Testing & Validation

### **Setup Tests** ✅
- Package imports verification
- Project module loading
- Configuration validation
- Data loading and structure
- Basic functionality checks

### **Example Demonstrations** ✅
- Basic usage patterns
- Parameter variation testing
- Data analysis examples
- Matrix validation demonstrations

## 📁 Project Structure

```
spx-prediction-interview/
├── 📄 Core Files
│   ├── main.py                 # Main execution
│   ├── preprocess_data.py      # Data preprocessing
│   ├── calculate_stats.py      # Statistical calculations
│   ├── evaluate_stats.py       # Matrix validation
│   └── test.py                # Original testing
├── ⚙️ Infrastructure
│   ├── config.py               # Configuration management
│   ├── utils.py                # Utility functions
│   ├── requirements.txt        # Dependencies
│   └── setup.py               # Package setup
├── 🧪 Testing & Examples
│   ├── test_setup.py          # Setup verification
│   ├── example_usage.py       # Usage examples
│   └── install.sh             # Installation script
├── 📚 Documentation
│   ├── README.md              # Main documentation
│   ├── PROJECT_OVERVIEW.md    # This file
│   └── readme.txt             # Original notes
├── 🛠️ Project Management
│   ├── Makefile               # Common commands
│   └── .gitignore             # Version control
└── 📊 Data & Results
    ├── data.csv               # Input financial data
    ├── *.csv                  # Generated results
    └── __pycache__/          # Python cache
```

## 🎯 Key Algorithms

### **EWMA Variance**
```python
alpha = 2.0 / (span + 1.0)
ewma_mean = alpha * x + (1 - alpha) * ewma_mean
ewma_var = alpha * sq_dev + (1 - alpha) * ewma_var
```

### **Blended Variance**
```python
blended_variance = ewma_variance1 * weight1 + ewma_variance2 * (1 - weight1)
```

### **Rolling Covariance**
```python
cov = ((x - mean_x) * (y - mean_y)).sum() / len(x)
```

## 🔍 Configuration Options

### **EWMA Parameters**
- `EWMA_SPAN1`: First span (default: 30)
- `EWMA_SPAN2`: Second span (default: 180)
- `EWMA_WEIGHT`: Blending weight (default: 0.5)

### **Rolling Parameters**
- `ROLLING_WINDOW_SIZE`: Window size (default: 30)
- `ROLLING_MIN_PERIODS`: Minimum periods (default: 1)

### **Matrix Validation**
- `PSD_TOLERANCE`: Eigenvalue tolerance (default: -1e-8)

## 📊 Output Files

The project generates several output files:
- `preprocess_data.csv` - Cleaned and processed data
- `blended_vars.csv` - Blended EWMA variance results
- `rolling_cov.csv` - Rolling covariance calculations
- `covariance_data.csv` - Assembled covariance matrices
- `PSD_result.csv` - PSD validation results

## 🚀 Next Steps

### **For Users**
1. **Install dependencies**: `pip install -r requirements.txt`
2. **Test setup**: `python test_setup.py`
3. **Run examples**: `python example_usage.py`
4. **Execute project**: `python main.py`

### **For Developers**
1. **Development setup**: `make dev-install`
2. **Code formatting**: `make format`
3. **Linting**: `make lint`
4. **Testing**: `make test`

### **For Contributors**
1. **Fork the repository**
2. **Create feature branch**
3. **Make changes and test**
4. **Submit pull request**

## 🎉 Project Status

**✅ COMPLETE SETUP ACHIEVED**

- All core functionality implemented and tested
- Comprehensive documentation provided
- Automated installation and testing scripts
- Professional project structure established
- Ready for immediate use and further development

## 📞 Support & Contact

This project is part of a quantitative finance interview process. For questions or issues:
- Check the documentation in `README.md`
- Run the test scripts to verify setup
- Review the example usage scripts
- Contact the repository owner for technical support

---

**🎯 The SPX Prediction Interview Project is now fully set up and ready for use!**
