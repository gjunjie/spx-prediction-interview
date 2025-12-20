"""
Configuration file for SPX Prediction Interview Project
Contains all configurable parameters and settings
"""

class Config:
    """Main configuration class"""
    
    # Data settings
    DATA_FILE = "sample_data.csv"  # Use sample data for repository (full data.csv excluded due to size)
    DATE_COLUMN = "Dates"
    DATE_FORMAT = "%m/%d/%Y"
    
    # EWMA parameters
    EWMA_SPAN1 = 30
    EWMA_SPAN2 = 180
    EWMA_WEIGHT = 0.5
    
    # Rolling covariance parameters
    ROLLING_WINDOW_SIZE = 30
    ROLLING_MIN_PERIODS = 1
    
    # Matrix validation parameters
    PSD_TOLERANCE = -1e-8
    
    # Data preprocessing
    REPLACE_ZERO_WITH_NAN = True
    SORT_COLUMNS_BY_FIRST_VALID = True
    
    # Output settings
    OUTPUT_DIR = "output"
    SAVE_INTERMEDIATE_RESULTS = True
    
    # Performance settings
    USE_TQDM_PROGRESS_BARS = True
    CHUNK_SIZE = 1000  # For large data processing
    
    # Special date filters (for data quality issues)
    SPECIAL_DATE_FILTERS = {
        "KC1 Comdty": {
            "start": "1988-12-09",
            "end": "1988-12-13"
        },
        "SM1 Index": [
            {
                "start": "1994-12-09",
                "end": "1997-12-31"
            },
            {
                "start": "1998-06-12",
                "end": "1998-09-18"
            }
        ]
    }
    
    # Logging
    LOG_LEVEL = "INFO"
    LOG_FILE = "spx_prediction.log"
    
    @classmethod
    def get_ewma_alpha(cls, span):
        """Calculate EWMA alpha parameter"""
        return 2.0 / (span + 1.0)
    
    @classmethod
    def get_ewma_spans(cls):
        """Get list of EWMA spans"""
        return [cls.EWMA_SPAN1, cls.EWMA_SPAN2]
    
    @classmethod
    def get_rolling_windows(cls):
        """Get list of rolling window sizes"""
        return [cls.ROLLING_WINDOW_SIZE]
