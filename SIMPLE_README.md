# Restaurant Inventory Prediction - Simple Version

## Quick Start Guide

This is the **console-based** version of the project. For the **Web Dashboard**, see `HOW_TO_RUN_WEB_APP.txt`.

### How to Run the Console Models

1. **Double-click `RUN_SIMPLE.bat`**
2. **Choose an option:**
   - Press `1` for LSTM Model
   - Press `2` for Prophet Model  
   - Press `3` for Real-time Simulation (Forecast vs Actual)
3. **Wait for completion** (2-5 minutes per model)
4. **Check the `Results` folder** for output graphs and CSV reports

### What You'll Get

Each option generates different outputs:

#### Option 1 & 2: Model Training
- **Console output** showing progress and metrics (MAE, RMSE)
- **Result graphs** saved in `Results/` folder:
  - `LSTM_Results.png` - LSTM model visualizations
  - `Prophet_Results.png` - Prophet model visualizations

#### Option 3: Real-time Simulation (Recommended)
- **Console progress** showing daily simulation
- **CSV Report** at `Results/simulation_report.csv` containing:
  - Date
  - Actual Demand vs Predicted Demand
  - Stock Levels (Start/End)
  - Order Recommendations
  - Safety Stock & Reorder Point calculations

### Project Structure

```
Project/
├── RUN_SIMPLE.bat          ← Run this file!
├── Code/
│   ├── simple_lstm.py      ← LSTM model
│   ├── simple_prophet.py   ← Prophet model (if exists)
│   ├── realtime_simulation.py  ← Simulation script
│   ├── inventory_strategy.py   ← Inventory logic
│   └── dataset/            ← Data files
├── Results/                ← Output appears here
├── backend/                ← Flask API (for web dashboard)
└── frontend/               ← React app (for web dashboard)
```

### Models Included

1. **LSTM (Long Short-Term Memory)**
   - Deep learning approach
   - **92.14% accuracy** for aggregate demand
   - Shows training loss, predictions, and error distribution

2. **Prophet (Facebook's Time Series Model)** (if available)
   - Statistical forecasting
   - Captures trends and seasonality
   - Shows forecast with confidence intervals

3. **Real-time Simulation**
   - Combines LSTM predictions with inventory strategy
   - Generates ORDER/WAIT recommendations
   - Tracks Days of Supply and Waste Risk

### Evaluation Metrics

Models report:
- **MAE (Mean Absolute Error)**: Average prediction error
- **RMSE (Root Mean Squared Error)**: Penalizes larger errors
- **MAPE (Mean Absolute Percentage Error)**: Error as percentage

Lower values = Better performance

### Upgrade to Web Dashboard

For a modern, visual experience with real-time charts and AI recommendations:
1. See `HOW_TO_RUN_WEB_APP.txt`
2. Features include:
   - Interactive stock tracking charts
   - AI Advisor panel with plain-English recommendations
   - Ingredient breakdown (Dough, Cheese, Sauce, Toppings)
   - Business Intelligence metrics (Days of Supply, Waste Risk)
   - Live MAPE/RMSE tracking

### Troubleshooting

**If you get an error:**
- Ensure Python 3.8+ is installed
- Run `pip install -r requirements.txt`
- Check that `Data/pizza_sales_daily.csv` exists

**If graphs don't appear:**
- Check the `Results` folder manually
- Graphs are saved even if the window doesn't pop up

### For Academic Submission

Include:
1. This README
2. Result graphs from `Results/` folder
3. `simulation_report.csv` showing forecasts and recommendations
4. Screenshots of console output showing metrics
5. (Optional) Screenshots of the web dashboard
