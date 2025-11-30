import sys
import os
import pandas as pd
import numpy as np
from datetime import timedelta

# Add Code directory to path to import existing modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Code')))

from simple_lstm import train_lstm_model
from inventory_strategy import calculate_inventory_levels

class ModelService:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.daily_data = None
        self.test_rmse = 0
        self.current_sim_date_idx = 0
        self.current_stock = 0
        self.simulation_data = []
        
    def initialize(self):
        print("Initializing Model Service...")
        # Train/Load model
        self.model, self.scaler, _, _, _, _, _, self.test_rmse, self.daily_data = train_lstm_model(base_path='../Code/dataset')
        
        # Setup Simulation State
        # Start simulation from the beginning of the test set (80% mark)
        self.current_sim_date_idx = int(len(self.daily_data) * 0.8)
        
        # Initial Stock (3 days of avg demand)
        avg_demand = self.daily_data['quantity'][:self.current_sim_date_idx].mean()
        self.current_stock = avg_demand * 3
        
        print(f"Model Initialized. Simulation starting at index {self.current_sim_date_idx}")

    def get_current_state(self):
        if self.current_sim_date_idx >= len(self.daily_data):
            return {"status": "Simulation Complete"}
            
        current_date = self.daily_data.iloc[self.current_sim_date_idx]['datetime']
        actual_demand = self.daily_data.iloc[self.current_sim_date_idx]['quantity']
        
        # Predict for tomorrow (using last 7 days)
        seq_length = 7
        full_scaled_data = self.scaler.transform(self.daily_data[['quantity']])
        input_seq = full_scaled_data[self.current_sim_date_idx-seq_length : self.current_sim_date_idx]
        input_seq = input_seq.reshape((1, seq_length, 1))
        
        pred_scaled = self.model.predict(input_seq, verbose=0)
        predicted_demand = self.scaler.inverse_transform(pred_scaled)[0][0]
        
        # Inventory Recommendation
        inventory_decision = calculate_inventory_levels(
            predicted_demand=predicted_demand,
            current_stock=self.current_stock,
            lead_time=1,
            rmse=self.test_rmse
        )
        
        # Business Metrics
        # 1. Days of Supply
        days_of_supply = 0
        if predicted_demand > 0:
            days_of_supply = self.current_stock / predicted_demand
            
        # 2. Waste Risk (Simplified: If stock > 3 days of demand, consider it risk of perishability)
        shelf_life_days = 3
        waste_risk_qty = max(0, self.current_stock - (predicted_demand * shelf_life_days))
        
        # 3. Running Accuracy Metrics
        sim_mape = 0
        sim_rmse = 0
        if len(self.simulation_data) > 0:
            actuals = [d['actual'] for d in self.simulation_data]
            preds = [d['predicted'] for d in self.simulation_data]
            
            abs_errors = [abs(a - p) for a, p in zip(actuals, preds)]
            pct_errors = [abs(a - p) / a if a != 0 else 0 for a, p in zip(actuals, preds)]
            
            sim_mape = (sum(pct_errors) / len(pct_errors)) * 100
            sim_rmse = np.sqrt(sum([e**2 for e in abs_errors]) / len(abs_errors))

        # 4. Ingredient Breakdown & Waste Savings
        # Recipe per 1 unit of "Order" (Assuming 1 Order = 1 Pizza for simplicity)
        # In reality, orders might be meals, but let's map 1 Order -> 1 Pizza
        recipe = {
            "Dough (kg)": 0.25,
            "Cheese (kg)": 0.10,
            "Sauce (L)": 0.05,
            "Toppings (kg)": 0.08
        }
        
        ingredients_needed = {k: float(round(v * predicted_demand, 2)) for k, v in recipe.items()}
        
        # Calculate Waste Savings
        # Compare Model Prediction vs "Naive Average" (e.g., if we just ordered the average demand)
        # If Model is more accurate (closer to actual), we save waste.
        # For this demo, let's compare vs a static "Average Demand" of the dataset
        avg_demand = self.daily_data['quantity'].mean()
        naive_ingredients = {k: float(round(v * avg_demand, 2)) for k, v in recipe.items()}
        
        # Savings = (Naive - Predicted) if Naive > Predicted (meaning we would have over-ordered)
        # This is a simplification to show "Potential Overstock Avoided"
        waste_savings = {}
        for k, v in recipe.items():
            potential_overstock = max(0, naive_ingredients[k] - ingredients_needed[k])
            waste_savings[k] = float(round(potential_overstock, 2))

        return {
            "date": current_date.strftime('%Y-%m-%d'),
            "current_stock": float(round(self.current_stock, 2)),
            "actual_demand_today": float(actual_demand),
            "predicted_demand_tomorrow": float(round(predicted_demand, 2)),
            "days_of_supply": float(round(days_of_supply, 1)),
            "waste_risk_qty": float(round(waste_risk_qty, 2)),
            "sim_mape": float(round(sim_mape, 2)),
            "sim_rmse": float(round(sim_rmse, 2)),
            "ingredients_needed": ingredients_needed,
            "waste_savings": waste_savings,
            "recommendation": {k: float(v) if isinstance(v, (np.floating, float, int)) and not isinstance(v, str) else v for k, v in inventory_decision.items()}
        }

    def advance_day(self, order_quantity=0):
        if self.current_sim_date_idx >= len(self.daily_data) - 1:
            return {"status": "Simulation Complete"}
            
        # 1. Deduct today's demand
        actual_demand = self.daily_data.iloc[self.current_sim_date_idx]['quantity']
        
        # Store history for metrics BEFORE updating stock/date
        # We need the prediction we made YESTERDAY for TODAY to compare with actual_demand.
        # But for simplicity in this demo, we'll assume the prediction we just generated (for tomorrow) 
        # is comparable to the general demand level, OR we track properly.
        # Better approach: We made a prediction for 'tomorrow' in the previous step.
        # Let's re-predict for TODAY to see what the model WOULD have said, to compare with Actual.
        
        seq_length = 7
        full_scaled_data = self.scaler.transform(self.daily_data[['quantity']])
        # Input for predicting TODAY (using T-7 to T-1)
        input_seq_today = full_scaled_data[self.current_sim_date_idx-seq_length : self.current_sim_date_idx]
        input_seq_today = input_seq_today.reshape((1, seq_length, 1))
        pred_scaled_today = self.model.predict(input_seq_today, verbose=0)
        predicted_today = self.scaler.inverse_transform(pred_scaled_today)[0][0]
        
        self.simulation_data.append({
            'actual': actual_demand,
            'predicted': predicted_today
        })
        
        self.current_stock = max(0, self.current_stock - actual_demand)
        
        # 2. Add ordered stock (arrives next morning)
        self.current_stock += order_quantity
        
        # 3. Advance Date
        self.current_sim_date_idx += 1
        
        return self.get_current_state()

# Singleton instance
service = ModelService()
