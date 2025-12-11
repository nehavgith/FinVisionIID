from fastapi import APIRouter
from typing import List, Dict, Any
from datetime import datetime, timedelta
import random

router = APIRouter()

def generate_dummy_growth_data() -> List[Dict[str, Any]]:
    # Generate dummy data for the last 30 days
    data = []
    base_value = 10000
    today = datetime.now()
    
    for i in range(30, -1, -1):
        date = today - timedelta(days=i)
        value = base_value * (1 + random.uniform(-0.02, 0.03))  # Random fluctuation
        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "value": round(value, 2)
        })
    
    return data

@router.get("/dashboard-data")
async def get_dashboard_data():
    # Dummy portfolio data
    portfolio = [
        {"asset": "AAPL", "qty": 10, "value": 2000, "allocation": 30},
        {"asset": "TSLA", "qty": 5, "value": 1200, "allocation": 20},
        {"asset": "GOOGL", "qty": 3, "value": 3500, "allocation": 35},
        {"asset": "Cash", "qty": 1, "value": 1000, "allocation": 15}
    ]
    
    # Generate dummy growth data
    growth_data = generate_dummy_growth_data()
    
    # Calculate total value
    total_value = sum(item["value"] for item in portfolio)
    
    return {
        "portfolio": portfolio,
        "total_value": round(total_value, 2),
        "growth_data": growth_data,
        "last_updated": datetime.now().isoformat()
    }
