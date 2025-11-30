from flask import Flask, jsonify, request
from flask_cors import CORS
from model_service import service

app = Flask(__name__)
CORS(app) # Enable CORS for React frontend

# Initialize model on startup
service.initialize()

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify(service.get_current_state())

@app.route('/api/simulate-day', methods=['POST'])
def simulate_day():
    data = request.json
    order_qty = data.get('order_quantity', 0)
    new_state = service.advance_day(order_quantity=float(order_qty))
    return jsonify(new_state)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
