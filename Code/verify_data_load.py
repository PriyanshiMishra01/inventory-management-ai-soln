import pandas as pd
import os

# Define paths
base_path = r'c:\Users\tanum\Downloads\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Code\dataset'
train_path = os.path.join(base_path, 'train.csv')
meal_path = os.path.join(base_path, 'meal_info.csv')
center_path = os.path.join(base_path, 'fulfilment_center_info.csv')

# Load data
print("Loading data...")
train_df = pd.read_csv(train_path)
meal_df = pd.read_csv(meal_path)
center_df = pd.read_csv(center_path)

# Merge data
print("Merging data...")
df = pd.merge(train_df, meal_df, on='meal_id', how='left')
df = pd.merge(df, center_df, on='center_id', how='left')

# Convert week to datetime (assuming week 1 starts at 2018-01-01)
print("Converting weeks to dates...")
start_date = pd.to_datetime('2018-01-01')
df['datetime'] = start_date + pd.to_timedelta((df['week'] - 1) * 7, unit='D')

# Rename columns to match model expectations (approximately)
# The existing code expects 'quantity', 'pizza_name', 'pizza_ingredients'
# We will map:
# num_orders -> quantity
# category -> pizza_name
# cuisine -> pizza_ingredients
df.rename(columns={
    'num_orders': 'quantity',
    'category': 'pizza_name',
    'cuisine': 'pizza_ingredients'
}, inplace=True)

print("Data columns:", df.columns)
print("Sample data:")
print(df[['datetime', 'quantity', 'pizza_name', 'pizza_ingredients']].head())

# Verify no NaNs in critical columns
print("Missing values:", df[['datetime', 'quantity', 'pizza_name', 'pizza_ingredients']].isnull().sum())
