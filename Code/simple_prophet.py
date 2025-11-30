import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error
import os

print("=" * 60)
print("RESTAURANT INVENTORY PREDICTION - PROPHET MODEL")
print("=" * 60)

# Load the dataset
print("\n[1/5] Loading dataset...")
base_path = 'dataset'
train_df = pd.read_csv(os.path.join(base_path, 'train.csv'))
meal_df = pd.read_csv(os.path.join(base_path, 'meal_info.csv'))
center_df = pd.read_csv(os.path.join(base_path, 'fulfilment_center_info.csv'))

# Merge data
df = pd.merge(train_df, meal_df, on='meal_id', how='left')
df = pd.merge(df, center_df, on='center_id', how='left')

# Convert week to datetime
start_date = pd.to_datetime('2018-01-01')
df['datetime'] = start_date + pd.to_timedelta((df['week'] - 1) * 7, unit='D')
df['quantity'] = df['num_orders']

print(f"[OK] Loaded {len(df)} records")
print(f"[OK] Date range: {df['datetime'].min()} to {df['datetime'].max()}")

# Aggregate by date
print("\n[2/5] Preparing data...")
daily_data = df.groupby('datetime').agg({'quantity': 'sum'}).reset_index()
daily_data = daily_data.sort_values('datetime')
daily_data.columns = ['ds', 'y']  # Prophet requires these column names

# Split data (80% train, 20% test)
split_idx = int(len(daily_data) * 0.8)
train_data = daily_data[:split_idx]
test_data = daily_data[split_idx:]

print(f"[OK] Training samples: {len(train_data)}")
print(f"[OK] Testing samples: {len(test_data)}")

# Build and train Prophet model
print("\n[3/5] Training Prophet model...")
model = Prophet(
    daily_seasonality=False,
    weekly_seasonality=True,
    yearly_seasonality=True,
    changepoint_prior_scale=0.05
)

model.fit(train_data)
print("[OK] Training complete!")

# Make predictions
print("\n[4/5] Making predictions...")
future = model.make_future_dataframe(periods=len(test_data), freq='W')
forecast = model.predict(future)

# Get predictions for train and test sets
train_pred = forecast[:len(train_data)]['yhat'].values
test_pred = forecast[len(train_data):len(train_data)+len(test_data)]['yhat'].values

# Calculate metrics
train_mae = mean_absolute_error(train_data['y'], train_pred)
train_rmse = np.sqrt(mean_squared_error(train_data['y'], train_pred))
test_mae = mean_absolute_error(test_data['y'], test_pred)
test_rmse = np.sqrt(mean_squared_error(test_data['y'], test_pred))

print("[OK] Predictions generated")

# Display results
print("\n[5/5] RESULTS")
print("=" * 60)
print(f"Training MAE:  {train_mae:.2f} orders")
print(f"Training RMSE: {train_rmse:.2f} orders")
print(f"Testing MAE:   {test_mae:.2f} orders")
print(f"Testing RMSE:  {test_rmse:.2f} orders")
print("=" * 60)

# Create visualizations
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Prophet Model - Restaurant Inventory Prediction Results', fontsize=16, fontweight='bold')

# Plot 1: Full Forecast
axes[0, 0].plot(daily_data['ds'], daily_data['y'], label='Actual', linewidth=2, alpha=0.7)
axes[0, 0].plot(forecast['ds'], forecast['yhat'], label='Forecast', linewidth=2, alpha=0.7)
axes[0, 0].fill_between(forecast['ds'], forecast['yhat_lower'], forecast['yhat_upper'], 
                         alpha=0.2, label='Confidence Interval')
axes[0, 0].axvline(x=train_data['ds'].iloc[-1], color='red', linestyle='--', linewidth=2, label='Train/Test Split')
axes[0, 0].set_title('Complete Forecast with Confidence Intervals', fontweight='bold')
axes[0, 0].set_xlabel('Date')
axes[0, 0].set_ylabel('Orders')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Test Set Predictions
axes[0, 1].plot(test_data['y'].values, label='Actual', linewidth=2, alpha=0.7, marker='o')
axes[0, 1].plot(test_pred, label='Predicted', linewidth=2, alpha=0.7, marker='s')
axes[0, 1].set_title('Test Set Predictions', fontweight='bold')
axes[0, 1].set_xlabel('Sample')
axes[0, 1].set_ylabel('Orders')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

# Plot 3: Trend Component
axes[1, 0].plot(forecast['ds'], forecast['trend'], linewidth=2, color='green')
axes[1, 0].set_title('Trend Component', fontweight='bold')
axes[1, 0].set_xlabel('Date')
axes[1, 0].set_ylabel('Trend')
axes[1, 0].grid(True, alpha=0.3)

# Plot 4: Weekly Seasonality
if 'weekly' in forecast.columns:
    axes[1, 1].plot(forecast['weekly'][:7], linewidth=2, marker='o', color='orange')
    axes[1, 1].set_title('Weekly Seasonality Pattern', fontweight='bold')
    axes[1, 1].set_xlabel('Day of Week')
    axes[1, 1].set_ylabel('Effect')
    axes[1, 1].set_xticks(range(7))
    axes[1, 1].set_xticklabels(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
    axes[1, 1].grid(True, alpha=0.3)
else:
    # Error distribution if weekly not available
    errors = test_data['y'].values - test_pred
    axes[1, 1].hist(errors, bins=30, edgecolor='black', alpha=0.7)
    axes[1, 1].set_title('Prediction Error Distribution', fontweight='bold')
    axes[1, 1].set_xlabel('Prediction Error')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].axvline(x=0, color='red', linestyle='--', linewidth=2)
    axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('../Results/Prophet_Results.png', dpi=300, bbox_inches='tight')
print("\n[OK] Results saved to: Results/Prophet_Results.png")
plt.show()

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE!")
print("=" * 60)
