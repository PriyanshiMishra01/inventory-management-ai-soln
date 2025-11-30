import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
import os

def create_sequences(data, seq_length=7):
    X, y = [], []
    for i in range(len(data) - seq_length):
        X.append(data[i:i+seq_length])
        y.append(data[i+seq_length])
    return np.array(X), np.array(y)

def train_lstm_model(base_path='dataset'):
    print("=" * 60)
    print("RESTAURANT INVENTORY PREDICTION - LSTM MODEL")
    print("=" * 60)

    # Load the dataset
    print("\n[1/6] Loading dataset...")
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
    print("\n[2/6] Preparing data...")
    daily_data = df.groupby('datetime').agg({'quantity': 'sum'}).reset_index()
    daily_data = daily_data.sort_values('datetime')

    # Split data (80% train, 20% test)
    split_idx = int(len(daily_data) * 0.8)
    train_data = daily_data[:split_idx]
    test_data = daily_data[split_idx:]

    print(f"[OK] Training samples: {len(train_data)}")
    print(f"[OK] Testing samples: {len(test_data)}")

    # Normalize data
    scaler = MinMaxScaler()
    train_scaled = scaler.fit_transform(train_data[['quantity']])
    test_scaled = scaler.transform(test_data[['quantity']])

    seq_length = 7
    X_train, y_train = create_sequences(train_scaled, seq_length)
    X_test, y_test = create_sequences(test_scaled, seq_length)

    print(f"[OK] Created sequences with lookback of {seq_length} days")

    # Build simple LSTM model
    print("\n[3/6] Building LSTM model...")
    model = Sequential([
        LSTM(50, activation='relu', return_sequences=True, input_shape=(seq_length, 1)),
        Dropout(0.2),
        LSTM(50, activation='relu'),
        Dropout(0.2),
        Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    print("[OK] Model compiled")
    print(f"[OK] Total parameters: {model.count_params():,}")

    # Train model
    print("\n[4/6] Training model (this may take a few minutes)...")
    history = model.fit(
        X_train, y_train,
        epochs=20,
        batch_size=32,
        validation_split=0.2,
        verbose=0
    )
    print("[OK] Training complete!")

    # Make predictions
    print("\n[5/6] Making predictions...")
    train_pred = model.predict(X_train, verbose=0)
    test_pred = model.predict(X_test, verbose=0)

    # Inverse transform
    train_pred = scaler.inverse_transform(train_pred)
    y_train_actual = scaler.inverse_transform(y_train)
    test_pred = scaler.inverse_transform(test_pred)
    y_test_actual = scaler.inverse_transform(y_test)

    # Calculate metrics
    train_mae = mean_absolute_error(y_train_actual, train_pred)
    train_rmse = np.sqrt(mean_squared_error(y_train_actual, train_pred))
    test_mae = mean_absolute_error(y_test_actual, test_pred)
    test_rmse = np.sqrt(mean_squared_error(y_test_actual, test_pred))

    print("[OK] Predictions generated")

    # Display results
    print("\n[6/6] RESULTS")
    print("=" * 60)
    print(f"Training MAE:  {train_mae:.2f} orders")
    print(f"Training RMSE: {train_rmse:.2f} orders")
    print(f"Testing MAE:   {test_mae:.2f} orders")
    print(f"Testing RMSE:  {test_rmse:.2f} orders")
    print("=" * 60)
    
    return model, scaler, history, y_train_actual, train_pred, y_test_actual, test_pred, test_rmse, daily_data

def plot_results(history, y_train_actual, train_pred, y_test_actual, test_pred):
    # Create visualizations
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('LSTM Model - Restaurant Inventory Prediction Results', fontsize=16, fontweight='bold')

    # Plot 1: Training Loss
    axes[0, 0].plot(history.history['loss'], label='Training Loss', linewidth=2)
    axes[0, 0].plot(history.history['val_loss'], label='Validation Loss', linewidth=2)
    axes[0, 0].set_title('Model Loss During Training', fontweight='bold')
    axes[0, 0].set_xlabel('Epoch')
    axes[0, 0].set_ylabel('Loss (MSE)')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # Plot 2: Training Predictions
    axes[0, 1].plot(y_train_actual[:100], label='Actual', linewidth=2, alpha=0.7)
    axes[0, 1].plot(train_pred[:100], label='Predicted', linewidth=2, alpha=0.7)
    axes[0, 1].set_title('Training Set Predictions (First 100 samples)', fontweight='bold')
    axes[0, 1].set_xlabel('Sample')
    axes[0, 1].set_ylabel('Orders')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)

    # Plot 3: Test Predictions
    axes[1, 0].plot(y_test_actual, label='Actual', linewidth=2, alpha=0.7)
    axes[1, 0].plot(test_pred, label='Predicted', linewidth=2, alpha=0.7)
    axes[1, 0].set_title('Test Set Predictions', fontweight='bold')
    axes[1, 0].set_xlabel('Sample')
    axes[1, 0].set_ylabel('Orders')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)

    # Plot 4: Error Distribution
    errors = y_test_actual - test_pred
    axes[1, 1].hist(errors, bins=30, edgecolor='black', alpha=0.7)
    axes[1, 1].set_title('Prediction Error Distribution', fontweight='bold')
    axes[1, 1].set_xlabel('Prediction Error')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].axvline(x=0, color='red', linestyle='--', linewidth=2, label='Zero Error')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('../Results/LSTM_Results.png', dpi=300, bbox_inches='tight')
    print("\n[OK] Results saved to: Results/LSTM_Results.png")
    # plt.show() # Commented out to avoid blocking execution

if __name__ == "__main__":
    model, scaler, history, y_train_actual, train_pred, y_test_actual, test_pred, test_rmse, daily_data = train_lstm_model()
    plot_results(history, y_train_actual, train_pred, y_test_actual, test_pred)
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
