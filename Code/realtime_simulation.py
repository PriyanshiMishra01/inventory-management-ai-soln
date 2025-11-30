import pandas as pd
import numpy as np
import os
from simple_lstm import train_lstm_model, create_sequences
from inventory_strategy import calculate_inventory_levels
from sklearn.metrics import mean_absolute_error, mean_squared_error

def run_simulation():
    print("=" * 60)
    print("REAL-TIME INVENTORY SIMULATION")
    print("=" * 60)

    # 1. Train/Load Model
    print("\n[1/4] Initializing Model...")
    # In a real scenario, we would load a saved model. 
    # Here we train it fresh to ensure we have the latest data context.
    model, scaler, history, y_train_actual, train_pred, y_test_actual, test_pred, test_rmse, daily_data = train_lstm_model()
    
    # 2. Setup Simulation Parameters
    print("\n[2/4] Setting up Simulation...")
    
    # We will simulate the "Test" period day by day
    # daily_data contains all data. We need to identify where the test set starts.
    split_idx = int(len(daily_data) * 0.8)
    
    # Initial Stock (Assume we start with enough stock for 3 days of average demand)
    avg_demand = daily_data['quantity'][:split_idx].mean()
    current_stock = avg_demand * 3
    
    simulation_results = []
    
    # Data for the simulation loop
    # We need the scaled data to make predictions
    full_scaled_data = scaler.transform(daily_data[['quantity']])
    
    print(f"Starting simulation from day {split_idx} to {len(daily_data)}")
    
    # 3. Simulation Loop
    print("\n[3/4] Running Daily Simulation...")
    
    # We need a sequence of 7 days to predict the next day
    seq_length = 7
    
    for i in range(split_idx, len(daily_data)):
        # Current "Date" in simulation
        current_date = daily_data.iloc[i]['datetime']
        actual_demand = daily_data.iloc[i]['quantity']
        
        # Prepare input for prediction (last 7 days known data)
        # In a real-time loop, this would be the most recent 7 days of data available
        input_seq = full_scaled_data[i-seq_length:i]
        input_seq = input_seq.reshape((1, seq_length, 1))
        
        # Predict
        pred_scaled = model.predict(input_seq, verbose=0)
        predicted_demand = scaler.inverse_transform(pred_scaled)[0][0]
        
        # Inventory Logic
        # We use the test_rmse from training as our variability metric
        inventory_decision = calculate_inventory_levels(
            predicted_demand=predicted_demand,
            current_stock=current_stock,
            lead_time=1, # Assume next day delivery
            rmse=test_rmse
        )
        
        # Simulate End of Day
        # Deduct actual usage
        stock_before_usage = current_stock
        current_stock = max(0, current_stock - actual_demand)
        
        # Receive Order (if any was placed yesterday - simplified: assume instant replenishment for this simulation step 
        # or we can say order placed today arrives tomorrow. Let's say Order Placed Today arrives Tomorrow morning)
        # For this simulation, let's assume we review stock at start of day, place order, and it arrives before next day.
        # So we add the order quantity to "Current Stock" effectively for tomorrow.
        
        order_qty = inventory_decision['order_quantity']
        current_stock += order_qty
        
        # Record Result
        simulation_results.append({
            'Date': current_date,
            'Actual_Demand': actual_demand,
            'Predicted_Demand': predicted_demand,
            'Error': abs(actual_demand - predicted_demand),
            'Start_Stock': stock_before_usage,
            'End_Stock': current_stock - order_qty, # Stock after usage, before replenishment
            'Order_Placed': order_qty,
            'Safety_Stock_Ref': inventory_decision['safety_stock'],
            'Reorder_Point_Ref': inventory_decision['reorder_point']
        })
        
        if i % 10 == 0:
            print(f"Day {i}: Pred={predicted_demand:.1f}, Actual={actual_demand:.1f}, Order={order_qty:.1f}")

    # 4. Generate Report
    print("\n[4/4] Generating Report...")
    results_df = pd.DataFrame(simulation_results)
    
    # Calculate Simulation Metrics
    sim_mae = mean_absolute_error(results_df['Actual_Demand'], results_df['Predicted_Demand'])
    sim_rmse = np.sqrt(mean_squared_error(results_df['Actual_Demand'], results_df['Predicted_Demand']))
    total_orders = results_df['Order_Placed'].sum()
    stockouts = len(results_df[results_df['End_Stock'] == 0])
    
    print("-" * 30)
    print(f"Simulation MAE: {sim_mae:.2f}")
    print(f"Simulation RMSE: {sim_rmse:.2f}")
    print(f"Total Orders Placed: {total_orders:.2f}")
    print(f"Days with Stockouts: {stockouts}")
    print("-" * 30)
    
    output_path = '../Results/simulation_report.csv'
    results_df.to_csv(output_path, index=False)
    print(f"[OK] Report saved to {output_path}")
    
    return results_df

if __name__ == "__main__":
    run_simulation()
