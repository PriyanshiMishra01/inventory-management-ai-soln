import json
import os

def update_lstm_notebook():
    file_path = r'c:\Users\tanum\Downloads\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Code\LSTM_model\LSTM_SEASON_PN2.ipynb'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    # New data loading code
    new_loading_code = [
        "import os\n",
        "# Load the dataset\n",
        "base_path = '../dataset'\n",
        "train_path = os.path.join(base_path, 'train.csv')\n",
        "meal_path = os.path.join(base_path, 'meal_info.csv')\n",
        "center_path = os.path.join(base_path, 'fulfilment_center_info.csv')\n",
        "\n",
        "train_df = pd.read_csv(train_path)\n",
        "meal_df = pd.read_csv(meal_path)\n",
        "center_df = pd.read_csv(center_path)\n",
        "\n",
        "# Merge data\n",
        "df = pd.merge(train_df, meal_df, on='meal_id', how='left')\n",
        "df = pd.merge(df, center_df, on='center_id', how='left')\n",
        "\n",
        "# Convert week to datetime (assuming week 1 starts at 2018-01-01)\n",
        "start_date = pd.to_datetime('2018-01-01')\n",
        "df['datetime'] = start_date + pd.to_timedelta((df['week'] - 1) * 7, unit='D')\n",
        "\n",
        "# Rename columns to match model expectations\n",
        "df.rename(columns={\n",
        "    'num_orders': 'quantity',\n",
        "    'category': 'pizza_name',\n",
        "    'cuisine': 'pizza_ingredients'\n",
        "}, inplace=True)\n",
        "\n",
        "df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')\n"
    ]

    # Update data loading cell (Cell 0 is imports, Cell 1 seems to be the one)
    # Based on previous view_file, the loading was in the same cell as imports or the one after.
    # Let's look for the cell containing "sam9.xlsx"
    
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = "".join(cell['source'])
            if "sam9.xlsx" in source:
                # Replace the content
                # We need to keep the imports if they are in the same cell
                if "import pandas" in source:
                    # It's the big cell with imports and loading
                    # We'll replace the loading part
                    new_source = []
                    for line in cell['source']:
                        if "sam9.xlsx" in line or "read_excel" in line or "concat" in line or "order_date" in line:
                            continue
                        new_source.append(line)
                    
                    # Insert new code after imports (approximate)
                    # Easier to just replace the whole cell with a clean version combining imports and new loading
                    
                    final_source = [
                        "import pandas as pd\n",
                        "import numpy as np\n",
                        "import matplotlib.pyplot as plt\n",
                        "from sklearn.preprocessing import MinMaxScaler\n",
                        "from sklearn.metrics import mean_absolute_error, mean_squared_error\n",
                        "import tensorflow as tf\n",
                        "from tensorflow.keras.models import Sequential\n",
                        "from tensorflow.keras.layers import LSTM, Dense, Dropout\n",
                        "from kerastuner import HyperModel, RandomSearch\n",
                        "from statsmodels.tsa.seasonal import seasonal_decompose\n",
                        "\n"
                    ] + new_loading_code + [
                        "\n",
                        "# Aggregate the data by date and pizza name to get the total quantity ordered each day for each pizza type\n",
                        "daily_data = df.groupby([pd.Grouper(key='datetime', freq='D'), 'pizza_name', 'pizza_ingredients']).agg({'quantity': 'sum'}).reset_index()\n",
                        "\n",
                        "# Function to create the LSTM model for hyperparameter tuning\n",
                        "class LSTMHyperModel(HyperModel):\n",
                        "    def __init__(self, look_back):\n",
                        "        self.look_back = look_back\n",
                        "\n",
                        "    def build(self, hp):\n",
                        "        model = Sequential()\n",
                        "        model.add(LSTM(units=hp.Int('units', min_value=50, max_value=200, step=50),\n",
                        "                       return_sequences=True, input_shape=(self.look_back, 1)))\n",
                        "        model.add(Dropout(rate=hp.Float('dropout', min_value=0.2, max_value=0.5, step=0.1)))\n",
                        "        model.add(LSTM(units=hp.Int('units', min_value=50, max_value=200, step=50),\n",
                        "                       return_sequences=True))\n",
                        "        model.add(Dropout(rate=hp.Float('dropout', min_value=0.2, max_value=0.5, step=0.1)))\n",
                        "        model.add(LSTM(units=hp.Int('units', min_value=50, max_value=200, step=50)))\n",
                        "        model.add(Dense(1))\n",
                        "        model.compile(loss='mean_squared_error', optimizer=tf.keras.optimizers.Adam(hp.Float('learning_rate', min_value=1e-4, max_value=1e-2, sampling='LOG')))\n",
                        "        return model\n",
                        "\n",
                        "# Function to process each pizza type separately\n",
                        "def process_pizza_type(pizza_name, pizza_ingredients, data, seasonalities=[7, 30, 90, 365]):\n",
                        "    # Filter data for the specific pizza type\n",
                        "    pizza_data = data[(data['pizza_name'] == pizza_name) & (data['pizza_ingredients'] == pizza_ingredients)]\n",
                        "    \n",
                        "    # Filter train and test data\n",
                        "    train_data = pizza_data[(pizza_data['datetime'] >= '2018-01-01') & (pizza_data['datetime'] <= '2019-12-31')]\n",
                        "    test_data = pizza_data[(pizza_data['datetime'] >= '2020-01-01') & (pizza_data['datetime'] <= '2020-12-31')]\n",
                        "    \n",
                        "    # Seasonal decomposition for multiple periods\n",
                        "    decompositions = []\n",
                        "    for period in seasonalities:\n",
                        "        if len(train_data) >= period * 2: # Check if enough data for decomposition\n",
                        "             decomposition = seasonal_decompose(train_data['quantity'], model='additive', period=period)\n",
                        "             decompositions.append(decomposition)\n",
                        "    \n",
                        "    if not decompositions:\n",
                        "        # Fallback if no decomposition possible\n",
                        "        combined_trend = train_data['quantity']\n",
                        "        combined_seasonal = pd.Series(0, index=train_data.index)\n",
                        "        combined_residual = pd.Series(0, index=train_data.index)\n",
                        "    else:\n",
                        "        # Combine decompositions\n",
                        "        combined_trend = sum(decomp.trend.dropna() for decomp in decompositions) / len(decompositions)\n",
                        "        combined_seasonal = sum(decomp.seasonal.dropna() for decomp in decompositions) / len(decompositions)\n",
                        "        combined_residual = sum(decomp.resid.dropna() for decomp in decompositions) / len(decompositions)\n",
                        "\n",
                        "    # Prepare the data for the LSTM model\n",
                        "    scaler = MinMaxScaler(feature_range=(0, 1))\n",
                        "    train_scaled = scaler.fit_transform(train_data[['quantity']])\n",
                        "    test_scaled = scaler.transform(test_data[['quantity']])\n",
                        "\n",
                        "    def create_dataset(dataset, look_back=1):\n",
                        "        X, Y = [], []\n",
                        "        for i in range(len(dataset)-look_back):\n",
                        "            a = dataset[i:(i+look_back), 0]\n",
                        "            X.append(a)\n",
                        "            Y.append(dataset[i + look_back, 0])\n",
                        "        return np.array(X), np.array(Y)\n",
                        "\n",
                        "    look_back = 30  # Look back period\n",
                        "    if len(train_scaled) <= look_back or len(test_scaled) <= look_back:\n",
                        "         return None # Not enough data\n",
                        "\n",
                        "    trainX, trainY = create_dataset(train_scaled, look_back)\n",
                        "    testX, testY = create_dataset(test_scaled, look_back)\n",
                        "\n",
                        "    # Reshape input to be [samples, time steps, features]\n",
                        "    trainX = np.reshape(trainX, (trainX.shape[0], trainX.shape[1], 1))\n",
                        "    testX = np.reshape(testX, (testX.shape[0], testX.shape[1], 1))\n",
                        "\n",
                        "    # Hyperparameter tuning\n",
                        "    tuner = RandomSearch(\n",
                        "        LSTMHyperModel(look_back),\n",
                        "        objective='val_loss',\n",
                        "        max_trials=5,\n",
                        "        executions_per_trial=1,\n",
                        "        directory='hyperparameter_tuning',\n",
                        "        project_name='lstm_pizza_forecast'\n",
                        "    )\n",
                        "\n",
                        "    tuner.search(trainX, trainY, epochs=20, batch_size=32, validation_data=(testX, testY), verbose=0)\n",
                        "    \n",
                        "    # Get the optimal hyperparameters\n",
                        "    best_hps = tuner.get_best_hyperparameters(num_trials=1)[0]\n",
                        "    \n",
                        "    # Build the model with the optimal hyperparameters and train it\n",
                        "    model = tuner.hypermodel.build(best_hps)\n",
                        "    model.fit(trainX, trainY, epochs=20, batch_size=32, validation_data=(testX, testY), verbose=0)\n",
                        "\n",
                        "    # Make predictions\n",
                        "    trainPredict = model.predict(trainX)\n",
                        "    testPredict = model.predict(testX)\n",
                        "\n",
                        "    # Inverse transform predictions and actual values\n",
                        "    trainPredict = scaler.inverse_transform(trainPredict)\n",
                        "    trainY = scaler.inverse_transform([trainY])\n",
                        "    testPredict = scaler.inverse_transform(testPredict)\n",
                        "    testY = scaler.inverse_transform([testY])\n",
                        "    \n",
                        "    # Calculate accuracy metrics\n",
                        "    trainScore = np.sqrt(mean_squared_error(trainY[0], trainPredict[:,0]))\n",
                        "    print(f'Train RMSE for {pizza_name}: {trainScore}')\n",
                        "    testScore = np.sqrt(mean_squared_error(testY[0], testPredict[:,0]))\n",
                        "    print(f'Test RMSE for {pizza_name}: {testScore}')\n",
                        "\n",
                        "    mae = mean_absolute_error(testY[0], testPredict[:,0])\n",
                        "    mse = mean_squared_error(testY[0], testPredict[:,0])\n",
                        "    rmse = np.sqrt(mse)\n",
                        "    mape = np.mean(np.abs((testY[0] - testPredict[:,0]) / testY[0])) * 100\n",
                        "\n",
                        "    print(f\"Mean Absolute Error (MAE) for {pizza_name} ({pizza_ingredients}): {mae}\")\n",
                        "    print(f\"Mean Squared Error (MSE) for {pizza_name} ({pizza_ingredients}): {mse}\")\n",
                        "    print(f\"Root Mean Squared Error (RMSE) for {pizza_name} ({pizza_ingredients}): {rmse}\")\n",
                        "    print(f\"Mean Absolute Percentage Error (MAPE) for {pizza_name} ({pizza_ingredients}): {mape}%\")\n",
                        "\n",
                        "    # Further analysis of accuracy metrics\n",
                        "    accuracy = 100 - mape\n",
                        "    print(f\"Accuracy for {pizza_name} ({pizza_ingredients}): {accuracy}%\")\n",
                        "\n",
                        "    # Prepare data for the individual pizza sheet\n",
                        "    forecast_df = test_data[look_back:].copy()\n",
                        "    forecast_df['Predicted'] = testPredict[:, 0]\n",
                        "    forecast_df['Actual'] = testY[0]\n",
                        "    \n",
                        "    # Error Analysis Plot\n",
                        "    error = forecast_df['Actual'] - forecast_df['Predicted']\n",
                        "    plt.figure(figsize=(15, 6))\n",
                        "    plt.plot(forecast_df['datetime'], error, label='Prediction Error')\n",
                        "    plt.xlabel('Date')\n",
                        "    plt.ylabel('Prediction Error')\n",
                        "    plt.title(f'Prediction Error Over Time for {pizza_name} ({pizza_ingredients})')\n",
                        "    plt.legend()\n",
                        "    plt.show()\n",
                        "\n",
                        "    # Plot the results\n",
                        "    plt.figure(figsize=(15, 6))\n",
                        "    plt.plot(forecast_df['datetime'], forecast_df['Actual'], label='Actual')\n",
                        "    plt.plot(forecast_df['datetime'], forecast_df['Predicted'], label='Forecast')\n",
                        "    plt.xlabel('Date')\n",
                        "    plt.ylabel('Quantity')\n",
                        "    plt.title(f'Actual vs Forecasted Pizza Demand for {pizza_name} ({pizza_ingredients})')\n",
                        "    plt.legend()\n",
                        "    plt.show()\n",
                        "\n",
                        "    return {\n",
                        "        'pizza_name': pizza_name,\n",
                        "        'pizza_ingredients': pizza_ingredients,\n",
                        "        'MAE': mae,\n",
                        "        'MSE': mse,\n",
                        "        'RMSE': rmse,\n",
                        "        'MAPE': mape,\n",
                        "        'Accuracy': accuracy,\n",
                        "        'forecast_df': forecast_df\n",
                        "    }\n"
                    ]
                    
                    cell['source'] = final_source
                    break
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f"Updated {file_path}")

def update_prophet_notebook():
    file_path = r'c:\Users\tanum\Downloads\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Code\Prophet_model\Prophet_HC.ipynb'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    new_loading_code = [
        "import pandas as pd\n",
        "from prophet import Prophet\n",
        "from sklearn.metrics import mean_absolute_error, mean_squared_error\n",
        "import numpy as np\n",
        "from itertools import product\n",
        "from joblib import Parallel, delayed\n",
        "import matplotlib.pyplot as plt\n",
        "import os\n",
        "\n",
        "# Load the dataset\n",
        "base_path = '../dataset'\n",
        "train_path = os.path.join(base_path, 'train.csv')\n",
        "meal_path = os.path.join(base_path, 'meal_info.csv')\n",
        "center_path = os.path.join(base_path, 'fulfilment_center_info.csv')\n",
        "\n",
        "train_df = pd.read_csv(train_path)\n",
        "meal_df = pd.read_csv(meal_path)\n",
        "center_df = pd.read_csv(center_path)\n",
        "\n",
        "# Merge data\n",
        "df = pd.merge(train_df, meal_df, on='meal_id', how='left')\n",
        "df = pd.merge(df, center_df, on='center_id', how='left')\n",
        "\n",
        "# Convert week to datetime (assuming week 1 starts at 2018-01-01)\n",
        "start_date = pd.to_datetime('2018-01-01')\n",
        "df['datetime'] = start_date + pd.to_timedelta((df['week'] - 1) * 7, unit='D')\n",
        "\n",
        "# Rename columns to match model expectations\n",
        "df.rename(columns={\n",
        "    'num_orders': 'quantity',\n",
        "    'category': 'pizza_name',\n",
        "    'cuisine': 'pizza_ingredients'\n",
        "}, inplace=True)\n",
        "\n",
        "df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')\n",
        "df = df.dropna(subset=['quantity'])\n",
        "\n",
        "# Ensure the data contains enough data\n",
        "min_date = df['datetime'].min()\n",
        "max_date = df['datetime'].max()\n",
        "\n",
        "# Split the data into training (2018-2019) and validation (2020)\n",
        "cutoff_date = pd.to_datetime('2019-12-31')\n",
        "train_df = df[df['datetime'] <= cutoff_date]\n",
        "test_df = df[df['datetime'] > cutoff_date]\n"
    ]

    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = "".join(cell['source'])
            if "sam9.xlsx" in source:
                # Replace the whole cell
                cell['source'] = new_loading_code
                break
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f"Updated {file_path}")

def update_lstm_qty_notebook():
    file_path = r'c:\Users\tanum\Downloads\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Predictive-Analysis-of-Restaurant-Inventory_Big-data-Project-main\Code\LSTM_model\LSTM_SEASON_QTY2.ipynb'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    new_loading_code = [
        "import os\n",
        "# Load the dataset\n",
        "base_path = '../dataset'\n",
        "train_path = os.path.join(base_path, 'train.csv')\n",
        "meal_path = os.path.join(base_path, 'meal_info.csv')\n",
        "center_path = os.path.join(base_path, 'fulfilment_center_info.csv')\n",
        "\n",
        "train_df = pd.read_csv(train_path)\n",
        "meal_df = pd.read_csv(meal_path)\n",
        "center_df = pd.read_csv(center_path)\n",
        "\n",
        "# Merge data\n",
        "df = pd.merge(train_df, meal_df, on='meal_id', how='left')\n",
        "df = pd.merge(df, center_df, on='center_id', how='left')\n",
        "\n",
        "# Convert week to datetime (assuming week 1 starts at 2018-01-01)\n",
        "start_date = pd.to_datetime('2018-01-01')\n",
        "df['datetime'] = start_date + pd.to_timedelta((df['week'] - 1) * 7, unit='D')\n",
        "\n",
        "# Rename columns to match model expectations\n",
        "df.rename(columns={\n",
        "    'num_orders': 'quantity',\n",
        "    'category': 'pizza_name',\n",
        "    'cuisine': 'pizza_ingredients'\n",
        "}, inplace=True)\n",
        "\n",
        "df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')\n"
    ]

    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = "".join(cell['source'])
            if "sam9.xlsx" in source:
                # Replace the content
                if "import pandas" in source:
                     final_source = [
                        "import pandas as pd\n",
                        "import numpy as np\n",
                        "import matplotlib.pyplot as plt\n",
                        "from sklearn.preprocessing import MinMaxScaler\n",
                        "from sklearn.metrics import mean_absolute_error, mean_squared_error\n",
                        "import tensorflow as tf\n",
                        "from tensorflow.keras.models import Sequential\n",
                        "from tensorflow.keras.layers import LSTM, Dense, Dropout\n",
                        "from kerastuner import HyperModel, RandomSearch\n",
                        "from statsmodels.tsa.seasonal import seasonal_decompose\n",
                        "\n"
                    ] + new_loading_code + [
                        "\n",
                        "# Aggregate the data by date to get the total quantity ordered each day\n",
                        "daily_data = df.groupby(pd.Grouper(key='datetime', freq='D')).agg({'quantity': 'sum'}).reset_index()\n",
                        "\n",
                        "# Filter train and test data\n",
                        "train_data = daily_data[(daily_data['datetime'] >= '2018-01-01') & (daily_data['datetime'] <= '2019-12-31')]\n",
                        "test_data = daily_data[(daily_data['datetime'] >= '2020-01-01') & (daily_data['datetime'] <= '2020-12-31')]\n"
                    ]
                     cell['source'] = final_source
                break
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f"Updated {file_path}")

if __name__ == "__main__":
    update_lstm_notebook()
    update_prophet_notebook()
    update_lstm_qty_notebook()
