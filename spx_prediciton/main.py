#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 28 18:50:35 2023

@author: jg
"""

import pandas as pd
import preprocess_data
import build_model
from preprocess_data import SP500DataPreprocessor
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score


class Param:
	data_file = "dataset/Processed_S&P.csv"


param_grid = {
}
    

if __name__ == "__main__":
    
    df = pd.read_csv(Param.data_file)
    
    processor = SP500DataPreprocessor(df)
    
    X, y = processor.process_SP500_data(target = 'detrend_close')
    
    data_warehouse = {}
    
    data_warehouse['seq_X_train'], \
    data_warehouse['seq_X_test'], \
    data_warehouse['seq_y_train'], \
    data_warehouse['seq_y_test'] \
    = preprocess_data.rolling_training_split(X, y)
    
    
    '''
    
    data_warehouse['X_train'], data_warehouse['X_test'], \
        data_warehouse['y_train'], data_warehouse['y_test'] \
            = preprocess_data.train_test_split(X, y)
    
    '''