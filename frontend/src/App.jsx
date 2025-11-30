import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Package, TrendingUp, AlertTriangle, RefreshCw, ShoppingCart, Activity, Trash2, BarChart2 } from 'lucide-react';

const API_URL = 'http://localhost:5000/api';

function App() {
  const [status, setStatus] = useState(null);
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState([]);

  const fetchStatus = async () => {
    try {
      const res = await axios.get(`${API_URL}/status`);
      setStatus(res.data);
      // Keep a simplified history for the graph
      if (res.data.date) {
        setHistory(prev => {
          // Avoid duplicates
          if (prev.length > 0 && prev[prev.length - 1].date === res.data.date) return prev;
          return [...prev, {
            date: res.data.date,
            stock: res.data.current_stock,
            predicted: res.data.predicted_demand_tomorrow,
            actual: res.data.actual_demand_today
          }].slice(-30); // Keep last 30 days
        });
      }
    } catch (err) {
      console.error("Error fetching status:", err);
    }
  };

  const simulateDay = async () => {
    setLoading(true);
    try {
      const orderQty = status?.recommendation?.action === 'ORDER' ? status.recommendation.order_quantity : 0;
      const res = await axios.post(`${API_URL}/simulate-day`, { order_quantity: orderQty });
      setStatus(res.data);
      if (res.data.date) {
        setHistory(prev => [...prev, {
          date: res.data.date,
          stock: res.data.current_stock,
          predicted: res.data.predicted_demand_tomorrow,
          actual: res.data.actual_demand_today
        }].slice(-30));
      }
    } catch (err) {
      console.error("Error simulating day:", err);
    }
    setLoading(false);
  };

  useEffect(() => {
    fetchStatus();
  }, []);

  if (!status) return <div className="flex items-center justify-center h-screen text-white bg-gray-900">Loading System...</div>;

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 text-gray-100 p-4 md:p-8 font-sans">
      {/* Background decoration */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-purple-500/10 rounded-full blur-3xl"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-blue-500/10 rounded-full blur-3xl"></div>
      </div>

      <div className="relative z-10 max-w-7xl mx-auto">
        <header className="mb-10 flex flex-col md:flex-row justify-between items-start md:items-center gap-6">
          <div className="space-y-2">
            <div className="flex items-center gap-3">
              <div className="p-3 bg-gradient-to-br from-orange-500/20 to-red-500/20 rounded-xl border border-orange-500/30">
                <Package className="w-8 h-8 text-orange-400" />
              </div>
              <h1 className="text-4xl md:text-5xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-orange-400 via-red-400 to-pink-400 drop-shadow-lg">
                Pizza Restaurant Inventory Optimization
              </h1>
            </div>
            <p className="text-gray-400 text-lg ml-16">AI-Powered Demand Prediction & Waste Reduction</p>
          </div>
          <div className="flex items-center gap-4 bg-gray-800/50 backdrop-blur-sm p-4 rounded-xl border border-gray-700/50 shadow-xl">
            <div className="text-right">
              <p className="text-xs text-gray-500 uppercase tracking-wider">Simulation Date</p>
              <p className="text-2xl font-mono font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-cyan-400">{status.date}</p>
            </div>
            <button
              onClick={simulateDay}
              disabled={loading || status.status === 'Simulation Complete'}
              className="flex items-center gap-2 px-6 py-3 bg-gradient-to-r from-blue-600 to-blue-500 hover:from-blue-500 hover:to-blue-400 rounded-xl font-semibold transition-all disabled:opacity-50 disabled:cursor-not-allowed shadow-lg shadow-blue-900/50 hover:shadow-blue-800/60 hover:scale-105 active:scale-95 duration-200"
            >
              {loading ? <RefreshCw className="animate-spin w-5 h-5" /> : <RefreshCw className="w-5 h-5" />}
              {status.status === 'Simulation Complete' ? 'Simulation Done' : 'Simulate Next Day'}
            </button>
          </div>
        </header>

        {/* Primary Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          {/* Current Stock Card */}
          <div className="group bg-gradient-to-br from-gray-800/80 to-gray-900/80 backdrop-blur-sm p-6 rounded-2xl border border-gray-700/50 shadow-2xl hover:shadow-blue-900/20 hover:border-blue-500/30 transition-all duration-300">
            <div className="flex justify-between items-start mb-4">
              <div>
                <p className="text-gray-400 text-sm uppercase tracking-wider font-medium">Current Stock Level</p>
                <h3 className="text-4xl font-bold text-white mt-2 group-hover:text-blue-300 transition-colors">{status.current_stock?.toLocaleString()}</h3>
                <p className="text-xs text-gray-500 mt-1">Units</p>
              </div>
              <div className="p-3 bg-gradient-to-br from-blue-500/20 to-cyan-500/20 rounded-xl border border-blue-500/30 group-hover:scale-110 transition-transform duration-300">
                <Package className="w-7 h-7 text-blue-400" />
              </div>
            </div>
            <div className="w-full bg-gray-700/50 h-3 rounded-full mt-4 overflow-hidden">
              <div
                className="bg-gradient-to-r from-blue-500 to-cyan-400 h-3 rounded-full transition-all duration-700 shadow-lg shadow-blue-500/50"
                style={{ width: `${Math.min(100, (status.current_stock / (status.recommendation?.target_stock || 1)) * 100)}%` }}
              ></div>
            </div>
            <p className="text-xs text-gray-500 mt-2">Target: {status.recommendation?.target_stock?.toLocaleString()}</p>
          </div>

          {/* Prediction Card */}
          <div className="group bg-gradient-to-br from-gray-800/80 to-gray-900/80 backdrop-blur-sm p-6 rounded-2xl border border-gray-700/50 shadow-2xl hover:shadow-purple-900/20 hover:border-purple-500/30 transition-all duration-300">
            <div className="flex justify-between items-start mb-4">
              <div>
                <p className="text-gray-400 text-sm uppercase tracking-wider font-medium">Predicted Demand</p>
                <h3 className="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-400 mt-2">{status.predicted_demand_tomorrow?.toLocaleString()}</h3>
                <p className="text-xs text-gray-500 mt-1">Tomorrow's Orders</p>
              </div>
              <div className="p-3 bg-gradient-to-br from-purple-500/20 to-pink-500/20 rounded-xl border border-purple-500/30 group-hover:scale-110 transition-transform duration-300">
                <TrendingUp className="w-7 h-7 text-purple-400" />
              </div>
            </div>
            <div className="mt-4 pt-4 border-t border-gray-700/50">
              <p className="text-sm text-gray-400 flex justify-between">
                <span>Actual Today:</span>
                <span className="text-white font-semibold">{status.actual_demand_today?.toLocaleString()}</span>
              </p>
            </div>
          </div>

          {/* Recommendation Card */}
          <div className={`group p-6 rounded-2xl border shadow-2xl transition-all duration-300 ${status.recommendation?.action === 'ORDER' ? 'bg-gradient-to-br from-red-900/30 to-orange-900/30 border-red-500/50 hover:border-red-400/70 hover:shadow-red-900/30' : 'bg-gradient-to-br from-green-900/30 to-emerald-900/30 border-green-500/50 hover:border-green-400/70 hover:shadow-green-900/30'}`}>
            <div className="flex justify-between items-start mb-4">
              <div>
                <p className={`text-xs font-bold uppercase tracking-wider ${status.recommendation?.action === 'ORDER' ? 'text-red-400' : 'text-green-400'}`}>
                  AI RECOMMENDATION
                </p>
                <h3 className="text-4xl font-bold text-white mt-2 group-hover:scale-105 transition-transform inline-block">{status.recommendation?.action}</h3>
              </div>
              <div className={`p-3 rounded-xl border group-hover:scale-110 transition-transform duration-300 ${status.recommendation?.action === 'ORDER' ? 'bg-red-500/20 border-red-500/40' : 'bg-green-500/20 border-green-500/40'}`}>
                {status.recommendation?.action === 'ORDER' ? <AlertTriangle className="w-7 h-7 text-red-400 animate-pulse" /> : <ShoppingCart className="w-7 h-7 text-green-400" />}
              </div>
            </div>
            {status.recommendation?.action === 'ORDER' && (
              <div className="mt-4 pt-4 border-t border-red-500/20">
                <p className="text-gray-300 text-sm">Recommended Order:</p>
                <p className="text-3xl font-bold text-red-300 mt-1">{status.recommendation?.order_quantity?.toLocaleString()}</p>
                <p className="text-xs text-gray-400 mt-1">Units</p>
              </div>
            )}
          </div>
        </div>

        {/* AI Advisor & Recipe Reference */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          {/* AI Advisor Panel */}
          <div className="md:col-span-2 bg-gradient-to-r from-blue-900/40 to-indigo-900/40 p-6 rounded-xl border border-blue-500/30 shadow-xl">
            <h2 className="text-xl font-bold mb-4 flex items-center gap-2 text-blue-300">
              <Activity className="w-5 h-5" />
              AI Inventory Advisor
            </h2>
            <div className="bg-gray-900/50 p-4 rounded-lg border border-gray-700/50">
              {status.recommendation?.action === 'ORDER' ? (
                <div>
                  <p className="text-lg font-semibold text-red-300 mb-2">⚠️ Action Required: Risk of Understocking</p>
                  <p className="text-gray-300">
                    Your <strong>Days of Supply</strong> is low ({status.days_of_supply} days).
                    To ensure continuous supply and avoid running out of ingredients for the <strong>{status.predicted_demand_tomorrow?.toLocaleString()}</strong> predicted orders,
                    we recommend placing an order for <strong>{status.recommendation?.order_quantity?.toLocaleString()}</strong> units immediately.
                  </p>
                </div>
              ) : (
                <div>
                  <p className="text-lg font-semibold text-green-300 mb-2">✅ Strategy: Waste Prevention</p>
                  <p className="text-gray-300">
                    You have sufficient stock ({status.days_of_supply} days).
                    Ordering more now would increase your <strong>Waste Risk</strong> (Overstocking).
                    The best strategy to reduce wastage is to <strong>WAIT</strong> and consume existing inventory.
                  </p>
                </div>
              )}
            </div>
          </div>

          {/* Recipe Reference */}
          <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-xl">
            <h2 className="text-lg font-bold mb-4 text-gray-300">Recipe Reference</h2>
            <p className="text-xs text-gray-500 mb-3">Ingredients per 1 Unit (Pizza)</p>
            <ul className="space-y-2 text-sm">
              <li className="flex justify-between border-b border-gray-700 pb-1">
                <span className="text-gray-400">Dough</span>
                <span className="font-mono text-blue-300">0.25 kg</span>
              </li>
              <li className="flex justify-between border-b border-gray-700 pb-1">
                <span className="text-gray-400">Cheese</span>
                <span className="font-mono text-blue-300">0.10 kg</span>
              </li>
              <li className="flex justify-between border-b border-gray-700 pb-1">
                <span className="text-gray-400">Sauce</span>
                <span className="font-mono text-blue-300">0.05 L</span>
              </li>
              <li className="flex justify-between">
                <span className="text-gray-400">Toppings</span>
                <span className="font-mono text-blue-300">0.08 kg</span>
              </li>
            </ul>
          </div>
        </div>

        {/* Business Intelligence Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          {/* Supply Health */}
          <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-xl">
            <div className="flex justify-between items-start mb-2">
              <div>
                <p className="text-gray-400 text-sm">Supply Health</p>
                <h3 className={`text-2xl font-bold mt-1 ${status.days_of_supply < 2 ? 'text-red-400' : 'text-green-400'}`}>
                  {status.days_of_supply} Days
                </h3>
              </div>
              <div className="p-3 bg-gray-700/50 rounded-lg">
                <Activity className="w-5 h-5 text-gray-300" />
              </div>
            </div>
            <p className="text-xs text-gray-500">Target: &gt; 2 Days to ensure Continuous Supply</p>
          </div>

          {/* Waste Monitor */}
          <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-xl">
            <div className="flex justify-between items-start mb-2">
              <div>
                <p className="text-gray-400 text-sm">Waste Risk (Overstock)</p>
                <h3 className={`text-2xl font-bold mt-1 ${status.waste_risk_qty > 0 ? 'text-orange-400' : 'text-green-400'}`}>
                  {status.waste_risk_qty?.toLocaleString()} Units
                </h3>
              </div>
              <div className="p-3 bg-gray-700/50 rounded-lg">
                <Trash2 className="w-5 h-5 text-gray-300" />
              </div>
            </div>
            <p className="text-xs text-gray-500">Potential waste if not sold within 3 days</p>
          </div>

          {/* Model Accuracy */}
          <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-xl">
            <div className="flex justify-between items-start mb-2">
              <div>
                <p className="text-gray-400 text-sm">Model Accuracy (Live)</p>
                <div className="flex gap-4 mt-1">
                  <div>
                    <span className="text-xs text-gray-500 block">MAPE</span>
                    <span className="text-xl font-bold text-blue-300">{status.sim_mape}%</span>
                  </div>
                  <div>
                    <span className="text-xs text-gray-500 block">RMSE</span>
                    <span className="text-xl font-bold text-blue-300">{status.sim_rmse}</span>
                  </div>
                </div>
              </div>
              <div className="p-3 bg-gray-700/50 rounded-lg">
                <BarChart2 className="w-5 h-5 text-gray-300" />
              </div>
            </div>
            <p className="text-xs text-gray-500">Updated daily based on actuals</p>
          </div>
        </div>

        {/* Kitchen View / Ingredient Planner */}
        <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-xl mb-8">
          <h2 className="text-xl font-bold mb-6 flex items-center gap-2">
            <Package className="w-5 h-5 text-yellow-400" />
            Kitchen View: Ingredient Planner
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {/* Ingredients Table */}
            <div>
              <h3 className="text-gray-400 text-sm mb-4 uppercase tracking-wider font-semibold">Ingredients Needed for Tomorrow</h3>
              <div className="overflow-hidden rounded-lg border border-gray-700">
                <table className="w-full text-left text-sm">
                  <thead className="bg-gray-900/50 text-gray-400">
                    <tr>
                      <th className="p-3">Ingredient</th>
                      <th className="p-3 text-right">Required Amount</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-gray-700">
                    {status.ingredients_needed && Object.entries(status.ingredients_needed).map(([name, amount]) => (
                      <tr key={name} className="hover:bg-gray-700/30 transition-colors">
                        <td className="p-3 font-medium text-gray-200">{name}</td>
                        <td className="p-3 text-right text-blue-300 font-mono">{amount}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            {/* Waste Savings Panel */}
            <div className="bg-gradient-to-br from-green-900/20 to-emerald-900/20 p-6 rounded-xl border border-green-500/30">
              <div className="flex items-center gap-3 mb-4">
                <div className="p-2 bg-green-500/20 rounded-lg">
                  <TrendingUp className="w-6 h-6 text-green-400" />
                </div>
                <div>
                  <h3 className="text-lg font-bold text-white">Waste Reduction Impact</h3>
                  <p className="text-xs text-green-400">AI vs Naive Average</p>
                </div>
              </div>

              <p className="text-gray-300 text-sm mb-4">
                By using AI predictions instead of ordering the average, you avoided overstocking:
              </p>

              <div className="space-y-3">
                {status.waste_savings && Object.entries(status.waste_savings).map(([name, saved]) => (
                  saved > 0 && (
                    <div key={name} className="flex justify-between items-center text-sm">
                      <span className="text-gray-400">{name}</span>
                      <span className="text-green-400 font-bold">+{saved} Saved</span>
                    </div>
                  )
                ))}
                {status.waste_savings && Object.values(status.waste_savings).every(v => v <= 0) && (
                  <p className="text-sm text-gray-500 italic">Demand is higher than average today - no overstock risk!</p>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* Charts Section */}
        <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-xl">
          <h2 className="text-xl font-bold mb-6 flex items-center gap-2">
            <TrendingUp className="w-5 h-5 text-blue-400" />
            Live Inventory & Demand Tracking
          </h2>
          <div className="h-[400px] w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={history}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="date" stroke="#9CA3AF" />
                <YAxis stroke="#9CA3AF" />
                <Tooltip
                  contentStyle={{ backgroundColor: '#1F2937', borderColor: '#374151', color: '#F3F4F6' }}
                  itemStyle={{ color: '#F3F4F6' }}
                />
                <Legend />
                <Line type="monotone" dataKey="stock" stroke="#3B82F6" strokeWidth={2} name="Stock Level" dot={false} />
                <Line type="monotone" dataKey="predicted" stroke="#A855F7" strokeWidth={2} name="Predicted Demand" dot={false} />
                <Line type="monotone" dataKey="actual" stroke="#10B981" strokeWidth={2} name="Actual Demand" dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
