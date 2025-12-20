#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 28 20:10:33 2023

@author: jg
"""

from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit
from sklearn.pipeline import Pipeline
import lightgbm as lgb
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score



def gradient_boosting_train_predict(X_train, y_train, X_test, y_test):

    # Define the model
    model = GradientBoostingRegressor(random_state = 0)
    
    # Fit the model
    model.fit(X_train, y_train)
    
    prediction = model.predict(X_test)
    
    return y_test, prediction
    
    
def rolling_prediction_gradient_boosting(data_warehouse):
    seq_X_train = data_warehouse['X_train']
    seq_X_test = data_warehouse['X_test']
    seq_y_train = data_warehouse['y_train']
    seq_y_test = data_warehouse['y_test']
    
    actual = []
    pred = []
    for i in range(0, len(seq_X_train)):
        _, temp_pred = gradient_boosting_train_predict(seq_X_train[i], seq_y_train[i], seq_X_test[i], seq_y_test[i])
        actual.append(seq_y_test[i])
        pred.append(temp_pred)
    
    return actual, pred

def tune_gradient_boosting(data_warehouse):
    X_train = data_warehouse['X_train']
    X_test = data_warehouse['X_test']
    y_train = data_warehouse['y_train']
    y_test = data_warehouse['y_test']
    model = GradientBoostingRegressor(random_state = 42)
    param_grid = {
        'n_estimators': [50, 100, 200],
        'learning_rate': [0.01, 0.1, 0.2],
        'max_depth': [3, 4, 5],
        'subsample': [0.8, 0.9, 1.0],
        }
    
    # Call the tune_model function
    best_params, best_model, test_mse = tune_model(model, param_grid, X_train, y_train, X_test, y_test)
    # Print the results
    print(f"Best Params: {best_params}")
    print(f"Best Model: {best_model}")
    print(f"Test Mean Squared Error: {test_mse:.2f}")
    
    return best_params


def tune_model(model, param_grid, X_train, y_train, X_test, y_test):
    
    # Create time series cross-validator
    tscv = TimeSeriesSplit(n_splits= 5)
    
    # Initialize GridSearchCV
    grid_search = GridSearchCV(estimator = model, param_grid = param_grid, cv = tscv, scoring = 'neg_mean_squared_error', n_jobs=-1)

    # Perform Grid Search
    grid_search.fit(X_train, y_train)

    # Get the best parameters and the best estimator
    best_params = grid_search.best_params_
    best_model = grid_search.best_estimator_

    # Predict using the best model on the test set
    y_pred = best_model.predict(X_test)

    # Evaluate the best model using Mean Squared Error
    mse = mean_squared_error(y_test, y_pred)

    # Return the best model and its performance
    return best_params, best_model, mse


