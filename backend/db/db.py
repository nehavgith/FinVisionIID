from typing import Any, Dict, Optional
from . import models

# In-memory storage for demo purposes
_db = {}

def save(item: Any) -> bool:
    """Dummy save function that prints the item being saved."""
    print(f"[DB] Saving item: {item}")
    if hasattr(item, 'user_id'):
        item_type = type(item).__name__
        key = f"{item_type}:{item.user_id}"
        _db[key] = item.dict()
        return True
    return False

def load(item_type: str, user_id: str) -> Optional[Dict[str, Any]]:
    """Dummy load function that returns a mock item."""
    key = f"{item_type}:{user_id}"
    if key in _db:
        return _db[key]
    
    # Return dummy data if not found
    if item_type == "UserProfile":
        return models.UserProfile(
            user_id=user_id,
            risk_appetite="Moderate",
            investment_goals=["Retirement", "Wealth Growth"]
        ).dict()
    elif item_type == "Portfolio":
        return {
            "user_id": user_id,
            "assets": [
                {"asset": "AAPL", "qty": 10, "value": 2000, "allocation": 30},
                {"asset": "TSLA", "qty": 5, "value": 1200, "allocation": 20},
                {"asset": "GOOGL", "qty": 3, "value": 3500, "allocation": 35},
                {"asset": "Cash", "qty": 1, "value": 1000, "allocation": 15}
            ],
            "total_value": 7700,
            "last_updated": "2025-12-09T12:00:00Z"
        }
    elif item_type == "Insights":
        return {
            "user_id": user_id,
            "alignment_score": 72,
            "risk_level": "Moderate",
            "suggestions": ["Increase equity exposure", "Diversify more"],
            "generated_at": "2025-12-09T12:00:00Z"
        }
    
    return None
