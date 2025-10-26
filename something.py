import pandas as pd
import numpy as np
from openai import OpenAI
import time
import json

# Step 1: Mount Google Drive (Check if already mounted)
from google.colab import drive
import os # Import the os module
try:
    drive.mount('/content/drive', force_remount=True)
except ValueError:
    print("Google Drive is already mounted.")

save_dir = '/content/drive/MyDrive/STAT4220_Project/modeling_data/'

stocks = ['CMCSA', 'CHTR', 'NKE', 'AMZN', 'KO', 'K', 'OXY', 'COP',
          'AXP', 'MS', 'MRK', 'MDT', 'DE', 'MMM', 'ADBE', 'NVDA',
          'DD', 'SCCO', 'PLD', 'AVB', 'EXC', 'D']

# Dictionary to store loaded and filtered dataframes
loaded_data = {}

for stock in stocks:
    filename = f'{stock}_final_modeling_data.csv'
    filepath = os.path.join(save_dir, filename)
    df_var = f"{stock.lower()}_final_df"

    try:
        df = pd.read_csv(filepath)
        print(f"✅ Loaded {filename}")

        # Filter for the most recent 7 years
        latest_date = df['date'].max()
        seven_years_ago = pd.to_datetime(latest_date) - pd.DateOffset(years=7)
        df_filtered = df[pd.to_datetime(df['date']) >= seven_years_ago].copy()

        loaded_data[stock] = df_filtered
        globals()[df_var] = df_filtered # Update global variables if they were used
        print(f"✅ Filtered {stock}_final_modeling_data.csv to the most recent 7 years ({len(df_filtered)} rows)")


    except FileNotFoundError:
        print(f"⚠️ File not found: {filename}")
    except Exception as e:
        print(f"Error loading or filtering {filename}: {e}")

print("\nFinished loading and filtering data.")

# You can now access the loaded and filtered dataframes using the loaded_data dictionary
# For example: cmcsa_final_df = loaded_data['CMCSA']
