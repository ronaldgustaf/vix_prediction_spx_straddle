import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

import os

import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score

# -------------------------------
# 1. Data Loading and Processing
# -------------------------------
def load_options_data(year=2023):
    """Load and process all monthly options files"""
    all_data = []
    for month in range(1, 13):
        file_path = f'./data_spx_options_chain/spx_eod_{year}{month:02d}.txt'
        if os.path.exists(file_path):
            df = pd.read_csv(file_path, sep=', ', parse_dates=['[QUOTE_DATE]', '[EXPIRE_DATE]'])
            new_cols = [x.replace('[', '').replace(']', '') for x in df.columns]
            df.columns = new_cols
            
            # Clean and filter columns
            keep_cols = ['QUOTE_DATE', 'EXPIRE_DATE', 'UNDERLYING_LAST', 'STRIKE',
                        'C_BID', 'C_ASK', 'P_BID', 'P_ASK', 'DTE', 
                        'STRIKE_DISTANCE_PCT']
            df = df[keep_cols].drop_duplicates()
            all_data.append(df)
    
    full_df = pd.concat(all_data).sort_values(['QUOTE_DATE', 'EXPIRE_DATE', 'STRIKE'])
    return full_df

options_df = load_options_data()

options_df.to_csv('./dataset/spx_options_data_2023.csv', index=False)