#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 28 18:48:18 2023

@author: jg
"""

import pandas as pd
import numpy as np

class SP500DataPreprocessor:
    def __init__(self, df):
        self.df = df
        pass
        
    def add_feature(self, feature_list = ['std_feature', 'time', 'difference']):
        # set data as index
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df.set_index('Date', inplace = True)
        
        if 'std_feature' in feature_list:
            self.df['7_day_std'] = self.df['mom'].rolling(window = 7).std()
            self.df['30_day_std'] = self.df['mom'].rolling(window = 30).std()
        
        if 'time' in feature_list:
            self.df['day'] = self.df.index.day
            self.df['month'] = self.df.index.month
        
        if 'difference' in feature_list:
            self.df['EMA_10-20'] = self.df['EMA_10'] - self.df['EMA_20']
            self.df['EMA_10-50'] = self.df['EMA_10'] - self.df['EMA_50']
        
        pass
    
    def add_PCA_features(self, columns, n_components):
        
        pass
    # create different target  
    def create_target(self, option):
        
        if option == '1_day_return':
            self.df['target'] = self.df['mom'].shift(-1)
            self.df = self.df[:-1]
            pass
        elif option == 'close':
            self.df['target'] = self.df['Close'].shift(-1)
            self.df = self.df[:-1]
            pass
        elif option == 'detrend_close':
            self.df['target'] = self.df['Close'].shift(-1) - self.df['EMA_10']
            self.df = self.df[9:-1]
            pass
        elif option == 'up_down':
            self.df['target'] = self.df['mom'].shift(-1)
            self.df['target'] = (self.df['target'] > 0).astype(int)
            self.df = self.df[:-1]
            pass
        elif option == 'close_diff':
            self.df['target'] = self.df['Close'].shift(-1) - self.df['Close']
            self.df = self.df[:-1]
            pass
        else:
            raise Exception("No option for target required")
            pass


    def handle_missing_value(self, handle_method = 1):
        
        # 200 days Moving Average as one of the features
        self.df = self.df[200:]
        
        # GBP JPY CAD CNY
        # FCHI FTSE GDAXI HSI SSEC
        # CAC-F DAX-F HSI-F KOSPI-F
        # The missing value are all returns and relative change
        # So we just fill it by 0.
        self.df = self.df.drop(columns=['GBP','JPY','CAD','CNY'], axis = 1)
        
        if handle_method == 1:
            self.df = self.df.fillna(0)
            
        elif handle_method == 2:
            numerical_features = self.df.select_dtypes(include = np.number).columns.tolist()
            features = [col for col in numerical_features if col != 'Close']
            self.df[numerical_features] = self.df[numerical_features].apply(lambda col: col.fillna(col.mean()), axis = 0)
            
        elif handle_method == 3:
            df_updown = self.df['mom'].shift(-1)
            df_updown = (df_updown > 0).astype(int)
            numerical_features = self.df.select_dtypes(include = np.number).columns.tolist()
            features = [col for col in numerical_features if col != 'Close']
            for Column in features:
                mean_value_0 = self.df.loc[df_updown == 0, Column].mean()
                mean_value_1 = self.df.loc[df_updown == 1, Column].mean()
                
                self.df.loc[(df_updown == 0) & (self.df[Column].isnull()), Column] = mean_value_0
                self.df.loc[(df_updown == 1) & (self.df[Column].isnull()), Column] = mean_value_1
            
            
        else:
            raise Exception("No support for the handle method input")
            
        pass
    
    # delete useless features
    def delete_feature(self, feature_list = ['Name']):
        # DGS5 FTSE XAU low importance
        feature_list.extend(['DGS5', 'FTSE', 'XAU'])
        
        # highly correlated 
        feature_list.extend(['TE2', 'TE3', 'Dollar index-F', 'DE5', 'DE6', 'DTB3', 'DTB6'] )
        
        for f in feature_list:
            self.df = self.df.drop(f, axis = 1)
            
        pass
    
    def process_SP500_data(self, target = 'close'):
        # create target
        self.create_target(target)
        
        # add new feature
        self.add_feature()
        
        # delete useless feature
        self.delete_feature()
        
        self.handle_missing_value()
        
        X = self.df.drop('target', axis = 1)
        y = self.df['target']
        
        return X, y
        
def train_test_split(X, y, test_start_date = '2016-01-01'):
    X_train = X[X.index < test_start_date]
    X_test = X[X.index >= test_start_date]
    
    y_train = y[y.index < test_start_date]
    y_test = y[y.index >= test_start_date]
    
    
    return X_train, X_test, y_train, y_test

def rolling_train_test_split(X, y, seq_len = 500):
    seq_X_train = []
    seq_y_train = []
    seq_X_test = []
    seq_y_test = []
    for index in range(len(X) - seq_len + 1):
        seq_X_train.append(X.iloc[index: index + seq_len - 1])
        seq_X_test.append(X.iloc[[index + seq_len - 1 ]])
        
        seq_y_train.append(y.iloc[index: index + seq_len - 1])
        seq_y_test.append(y.iloc[[index + seq_len - 1]])
        
    return seq_X_train, seq_X_test, seq_y_train, seq_y_test

def LSTM_data_prep(X, y, seq_len = 30):
    seq_X = []
    seq_y = []
    X = X.values
    y = y.values
    for index in range(0, len(X) - seq_len):
        seq_X.append(X[index:index + seq_len])
        seq_y.append(y[index + seq_len])
        
    return np.array(seq_X), np.array(seq_y)
    
    
        