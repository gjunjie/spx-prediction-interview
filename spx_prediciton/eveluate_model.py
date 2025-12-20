#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 28 22:01:47 2023

@author: jg
"""

import pandas as pd
import numpy as np

# Assume that we can trade after close and sell at the close of the next day.
def calculate_sharpe_ratio(buy_flags, df_prices, risk_free_rate = 0.0, trading_period = 252):
    buy_flags = pd.Series(buy_flags)
    
    returns = df_prices.pct_change().shift(-1)
    strategy_returns = returns * buy_flags
    excess_return = strategy_returns - (risk_free_rate / trading_period)
    sharpe_ratio = np.sqrt(trading_period) * (excess_return.mean() / excess_return.std())

    return sharpe_ratio

def calculate_calmar_ratio(buy_flags, df_prices, risk_free_rate = 0.0, trading_period = 252):
    buy_flags = pd.Series(buy_flags)
    
    returns = df_prices.pct_change().shift(-1)
    strategy_returns = (1 + returns * buy_flags).cumprod()
    strategy_returns = strategy_returns.dropna()
    
    total_years = len(df_prices) / trading_period
    annual_rate_return = (strategy_returns.iloc[-1])**(1/total_years) - 1 - risk_free_rate
    
    # Calculate the max drawdown
    running_max = strategy_returns.cummax()
    drawdowns = 1 - strategy_returns / running_max
    max_drawdown = drawdowns.max()
    
    # Calculate the Calmar Ratio
    calmar_ratio = annual_rate_return / max_drawdown
    
    return calmar_ratio

def eveluate_model(buy_flags, df_prices, risk_free_rate, weight = 0.5):
    sharp_ratio = calculate_sharpe_ratio(buy_flags, df_prices)
    calmar_ratio = calculate_calmar_ratio(buy_flags, df_prices)
    
    return weight*sharp_ratio + (1 - weight)*calmar_ratio

def calculate_same_direction_pct(actual, prediction):
    count = 0
    
    for i in range(0, len(prediction)):
        if actual[i][0] * prediction[i] > 0:
            count += 1
    
    pct = float(count)/float(len(actual))
    return pct
        
        
        
        
        