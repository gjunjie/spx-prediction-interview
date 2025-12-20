# SPX Prediction Project

A comprehensive quantitative finance project for S&P 500 (SPX) prediction using advanced statistical methods, machine learning models, and regime change detection techniques.

## Project Overview

This repository contains multiple approaches to SPX prediction and analysis:

- **Statistical Analysis**: EWMA variance calculations, rolling covariance analysis, and correlation matrix validation
- **Machine Learning Models**: Gradient boosting, LSTM, Random Forest, and ensemble methods
- **Regime Change Detection**: CUSUM-based and cluster-based regime identification
- **Extended Methods**: Gaussian Mixture Models and Graph-based approaches

## Repository Structure

```
spx_prediction/
├── stats_calc/              # Statistical calculations and analysis
│   ├── main.py              # Main execution script
│   ├── preprocess_data.py   # Data preprocessing
│   ├── calculate_stats.py   # EWMA, covariance calculations
│   ├── evaluate_stats.py    # Matrix validation
│   ├── config.py            # Configuration management
│   ├── utils.py             # Utility functions
│   ├── requirements.txt     # Python dependencies
│   └── README.md            # Detailed documentation
│
├── spx_prediciton/          # Main prediction models
│   ├── main.py              # Main execution
│   ├── preprocess_data.py   # Data preprocessing
│   ├── build_model.py       # Model building
│   ├── eveluate_model.py    # Model evaluation
│   ├── dataset/             # Data files
│   └── *.ipynb              # Jupyter notebooks for analysis
│
└── extend/                  # Extended methods and experiments
    ├── Gaussian_Mixture_Model.ipynb
    ├── Graph-based_Method.ipynb
    ├── LSTM_RandomForest.ipynb
    └── Supplyment.pdf       # Supplementary documentation
```

## Features

### Statistical Analysis (`stats_calc/`)
- **EWMA Variance**: Exponential Weighted Moving Average variance with custom spans
- **Blended Variance**: Weighted combination of multiple EWMA variances
- **Rolling Covariance**: Window-based covariance calculations
- **Matrix Validation**: Positive Semi-Definite (PSD) property checking

### Prediction Models (`spx_prediciton/`)
- Gradient Boosting (Classification & Regression)
- Model evaluation and performance metrics
- Data preprocessing and feature engineering
- Exploratory Data Analysis (EDA)

### Extended Methods (`extend/`)
- Gaussian Mixture Models for regime identification
- Graph-based methods for market structure analysis
- LSTM and Random Forest ensemble approaches

## Getting Started

### Prerequisites

- Python 3.8+
- Required packages (see `stats_calc/requirements.txt`)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd spx_prediction
```

2. Install dependencies:
```bash
cd stats_calc
pip install -r requirements.txt
```

3. For automated setup (Unix/Mac):
```bash
cd stats_calc
chmod +x install.sh
./install.sh
```

## Usage

### Statistical Analysis
```bash
cd stats_calc
python main.py
```

### Prediction Models
```bash
cd spx_prediciton
python main.py
```

### Jupyter Notebooks
Open and run the relevant notebooks in `spx_prediciton/` or `extend/` directories.

## Documentation

- **`stats_calc/README.md`**: Detailed documentation for statistical calculations
- **`stats_calc/PROJECT_OVERVIEW.md`**: Complete project setup and overview
- **`extend/Supplyment.pdf`**: Supplementary documentation for extended methods

## Data

The project uses financial time series data including:
- S&P 500 index data
- Commodity prices
- Currency exchange rates
- Energy consumption data

Data files are located in:
- `spx_prediciton/dataset/`
- `stats_calc/data.csv`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

[Specify your license here]

## Contact

[Add contact information if needed]

