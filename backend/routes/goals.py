from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class GoalInput(BaseModel):
    text: str

@router.post("/goals")
async def process_goal(goal_input: GoalInput):
    # Dummy implementation - in a real app, this would process the goal text
    return {
        "goal_type": "Wealth Growth",
        "duration_years": 5
    }
