import numpy as np

def calculate_inventory_levels(predicted_demand, current_stock, lead_time=1, service_level_factor=1.65, rmse=10):
    """
    Calculate inventory recommendations based on predicted demand.
    
    Args:
        predicted_demand (float): The forecasted demand for the next period.
        current_stock (float): Current inventory level.
        lead_time (int): Days to replenish stock.
        service_level_factor (float): Z-score for service level (1.65 for ~95%).
        rmse (float): Root Mean Squared Error of the model (proxy for demand variability).
        
    Returns:
        dict: Recommendation details including Safety Stock, Reorder Point, and Order Quantity.
    """
    
    # 1. Calculate Safety Stock
    # Safety Stock = Z * RMSE * sqrt(Lead Time)
    # We use RMSE as a proxy for standard deviation of demand during lead time
    safety_stock = service_level_factor * rmse * np.sqrt(lead_time)
    
    # 2. Calculate Reorder Point
    # Reorder Point = (Average Daily Usage * Lead Time) + Safety Stock
    # Here we use predicted_demand as the expected usage
    reorder_point = (predicted_demand * lead_time) + safety_stock
    
    # 3. Calculate Order Quantity
    # If current stock is below reorder point, order enough to reach a target level
    # Target Level could be Reorder Point + Economic Order Quantity (EOQ) or just Reorder Point + Buffer
    # For simplicity, let's aim to top up to (Reorder Point + 2 days of demand)
    target_stock = reorder_point + (2 * predicted_demand)
    
    order_quantity = 0
    if current_stock < reorder_point:
        order_quantity = target_stock - current_stock
        
    return {
        "predicted_demand": round(predicted_demand, 2),
        "current_stock": round(current_stock, 2),
        "safety_stock": round(safety_stock, 2),
        "reorder_point": round(reorder_point, 2),
        "target_stock": round(target_stock, 2),
        "order_quantity": round(max(0, order_quantity), 2),
        "action": "ORDER" if order_quantity > 0 else "WAIT"
    }
