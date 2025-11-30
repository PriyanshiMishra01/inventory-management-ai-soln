# Pizza Restaurant Inventory Optimization

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![React](https://img.shields.io/badge/React-18-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)
![Flask](https://img.shields.io/badge/Flask-3.x-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

> **AI-powered inventory management system** for pizza restaurants that predicts demand, optimizes stock levels, and reduces waste through intelligent forecasting and real-time decision support.

---

## 📋 Project Overview

This comprehensive solution combines **machine learning models** (LSTM and Prophet) with a **modern web dashboard** to deliver actionable insights for restaurant managers.

### 🎬 Live Demo

> **Note**: Add screenshots/GIF of your dashboard here for better GitHub presentation

![Dashboard Preview](./assets/dashboard-preview.png) <!-- Add your screenshot -->

---

## 🎯 Key Objectives

✅ **Demand Prediction** - Forecast tomorrow's orders using LSTM neural networks  
✅ **Waste Reduction** - Prevent overstocking and spoilage through AI recommendations  
✅ **Continuous Supply** - Avoid stockouts with "Days of Supply" monitoring  
✅ **Ingredient Planning** - Break down orders into specific ingredient requirements  
✅ **Real-time Decision Support** - Get AI-driven ORDER/WAIT recommendations  

---

## ✨ Key Features

### 🖥️ Live Web Dashboard

<table>
<tr>
<td width="50%">

**Interactive Visualization**
- Real-time stock tracking charts
- Predicted vs Actual demand comparison
- Historical trend analysis
- Responsive design for all devices

</td>
<td width="50%">

**AI-Powered Insights**
- Plain-English recommendation explanations
- Risk alerts (Understocking/Overstocking)
- Live accuracy metrics (MAPE/RMSE)
- Days of supply monitoring

</td>
</tr>
</table>

### 🍕 Ingredient Intelligence

- **Recipe Breakdown**: Automatically calculate dough (0.25kg), cheese (0.10kg), sauce (0.05L), and toppings (0.08kg) per pizza
- **Waste Savings Calculator**: See exactly how many kg/L saved vs naive ordering
- **Kitchen View**: Procurement-ready ingredient lists for tomorrow's needs

### 📊 Machine Learning Models

| Model | Accuracy | Best For |
|-------|----------|----------|
| **LSTM** | 92.14% | Aggregate demand prediction (Primary model) |
| **Prophet** | 68.14% | Individual pizza-wise forecasting (Comparison) |

---

## 🛠️ Tech Stack

<table>
<tr>
<td width="33%" valign="top">

**Backend**
- Flask (API)
- TensorFlow/Keras (LSTM)
- Pandas & NumPy
- Scikit-learn

</td>
<td width="33%" valign="top">

**Frontend**
- React.js
- Vite
- TailwindCSS
- Recharts
- Lucide React

</td>
<td width="33%" valign="top">

**ML Models**
- LSTM (Primary)
- Prophet (Comparison)

</td>
</tr>
</table>

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.8+
Node.js 16+
pip and npm
```

### Installation

#### 1️⃣ Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/Pizza-Restaurant-Inventory-Optimization.git
cd Pizza-Restaurant-Inventory-Optimization
```

#### 2️⃣ Start the Backend (Flask API)
```bash
cd backend
pip install -r requirements.txt
python app.py
```
✅ Wait for: **"Model Initialized. Simulation starting..."**

#### 3️⃣ Start the Frontend (React Dashboard)
Open a new terminal:
```bash
cd frontend
npm install
npm run dev
```
✅ Dashboard opens at: **http://localhost:5173**

---

## 📊 Dashboard Features

### Main Metrics Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│  Current Stock    │  Predicted Demand  │  AI Recommendation │
│     2,481,171     │      852,638       │      ⚠️ ORDER      │
│   ████████░░ 80%  │   Tomorrow's Est.  │    Qty: 123,456    │
└─────────────────────────────────────────────────────────────┘
```

### AI Inventory Advisor
- **Understocking Alert**: _"Your Days of Supply is low (1.2 days). Order now to ensure continuous supply for 852,638 predicted orders."_
- **Waste Prevention**: _"You have sufficient stock (3.5 days). Ordering more would increase waste risk. Best strategy: WAIT."_

### Business Intelligence Panel

| Metric | Current | Status |
|--------|---------|--------|
| **Supply Health** | 2.9 Days | 🟢 Safe (>2 days) |
| **Waste Risk** | 245,891 Units | 🟡 Monitor |
| **Model MAPE** | 12.45% | 🟢 Good |
| **Model RMSE** | 84,102 | 📊 Updating |

### Kitchen View - Ingredient Planner

**For Tomorrow's 852,638 Orders:**

| Ingredient | Quantity Needed | Waste Savings |
|------------|-----------------|---------------|
| 🌾 Dough | 213,159.5 kg | +5.2 kg saved |
| 🧀 Cheese | 85,263.8 kg | +2.1 kg saved |
| 🍅 Sauce | 42,631.9 L | +1.0 L saved |
| 🥬 Toppings | 68,211.0 kg | +1.7 kg saved |

---

## 📁 Project Structure

```
Pizza-Restaurant-Inventory-Optimization/
├── 📂 Code/
│   ├── simple_lstm.py              # Core LSTM model
│   ├── inventory_strategy.py       # Reorder point logic
│   ├── realtime_simulation.py      # Console-based simulation
│   └── dataset/                    # CSV data files
├── 📂 backend/
│   ├── app.py                      # Flask API server
│   ├── model_service.py            # Model wrapper & simulation engine
│   └── requirements.txt            # Python dependencies
├── 📂 frontend/
│   ├── src/
│   │   ├── App.jsx                 # Main React dashboard
│   │   └── index.css               # Tailwind styles
│   ├── package.json                # Node dependencies
│   └── vite.config.js              # Build configuration
├── 📂 Results/
│   └── simulation_report.csv       # Simulation output
├── 📄 README.md                    # This file
├── 📄 HOW_TO_RUN.txt               # Detailed instructions
├── 📄 HOW_TO_RUN_WEB_APP.txt       # Web dashboard guide
└── 📄 GITHUB_PUSH_GUIDE.md         # GitHub deployment guide
```

---

## 📈 Performance Metrics

### LSTM Model (Primary)

| Dataset | MAE | RMSE | Accuracy |
|---------|-----|------|----------|
| **Training** | 98,213 | 131,482 | 93%+ |
| **Testing** | 64,689 | 79,722 | 92.14% |

### Real-time Simulation Results
- **29 days** of historical data tested
- **MAPE**: Ranges from 12-15% (updated live)
- **RMSE**: ~84,000 orders (updated daily)
- **Waste Savings**: 10-15 kg cheese per day on average

---

## 📖 How It Works

### 1. Model Training 🧠
On startup, the LSTM model trains on **2+ years** of historical pizza sales data (2018-2020) using a **7-day lookback window**.

### 2. Demand Prediction 📊
For each day, the model predicts tomorrow's demand based on the last 7 days of actual sales.

### 3. Inventory Strategy 📦
The system applies a **reorder point policy**:
```python
Safety Stock = 1.69 × RMSE  # 95% service level
Reorder Point = Predicted Demand + Safety Stock
Target Stock = 10 × Daily Demand

if Current Stock < Reorder Point:
    Recommendation = "ORDER"
else:
    Recommendation = "WAIT"
```

### 4. Ingredient Breakdown 🍕
Uses a standard pizza recipe to calculate procurement quantities.

### 5. Waste Calculation ♻️
Compares AI prediction vs naive average to show potential overstock avoided.

---

## 🎓 Deliverables Achieved

✅ **Forecast vs Actual Usage Comparison** - Interactive chart + CSV report  
✅ **Inventory Recommendation Strategy** - Reorder point policy with AI explanations  
✅ **Metrics (MAPE, RMSE)** - Displayed live in dashboard  
✅ **Waste Reduction Analysis** - Ingredient-level savings calculator  
✅ **Continuous Supply Assurance** - Days of Supply monitoring with alerts  

---

## 🔮 Future Enhancements

- [ ] **Multi-item Inventory**: Track different pizza types separately
- [ ] **Real POS Integration**: Connect with actual point-of-sale systems
- [ ] **Weather Data**: Incorporate weather forecasts for better predictions
- [ ] **Event Calendar**: Account for holidays and special events
- [ ] **Supplier API**: Automated ordering through supplier platforms
- [ ] **Mobile App**: On-the-go management for restaurant owners
- [ ] **Multi-location**: Support for restaurant chains
- [ ] **Cost Optimization**: Factor in ingredient costs and profit margins

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🏢 Organization

**IntelliCode Solution Private Limited**  
*Confidential – IntelliCode Solution Pvt. Ltd.*

---

## 🏛️ Academic Institution

**SR Institute of Management and Technology**  
Department of Computer Science and Engineering  
(Artificial Intelligence and Machine Learning)

---

## 📚 References

1. [Top 10 Challenges in Restaurant Inventory Management](https://www.fieldos.co/blog/top-10-challenges-in-restaurant-inventory-management)
2. [Pizza Sales Dataset - Kaggle](https://www.kaggle.com/datasets/shilongzhuang/pizza-sales)
3. [TensorFlow LSTM Documentation](https://www.tensorflow.org/api_docs/python/tf/keras/layers/LSTM)
4. [Facebook Prophet Documentation](https://facebook.github.io/prophet/)
5. [Statsmodels Time Series Analysis](https://www.statsmodels.org/stable/tsa.html)

---

## 📞 Contact & Support

- **GitHub Issues**: For bug reports and feature requests
- **Email**: [Your Email]
- **LinkedIn**: [Your LinkedIn]

---

## 🌟 Acknowledgments

- Dataset sourced from Kaggle Pizza Sales Dataset
- Inspired by real-world challenges in the Food & Beverage industry
- Built with modern web technologies and ML best practices

---

<div align="center">

**⭐ If you find this project helpful, please give it a star! ⭐**

**Built with ❤️ for the Food & Beverage Industry**

</div>
