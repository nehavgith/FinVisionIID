from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class UserProfile(BaseModel):
    user_id: str
    risk_appetite: Optional[str] = None
    investment_goals: Optional[List[str]] = None
    
class Portfolio(BaseModel):
    user_id: str
    assets: List[Dict[str, Any]]
    total_value: float
    last_updated: str

class Insights(BaseModel):
    user_id: str
    alignment_score: int
    risk_level: str
    suggestions: List[str]
    generated_at: str
