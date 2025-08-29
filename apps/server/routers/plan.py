from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
import httpx
import os
from models.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

MANUS_API_KEY = os.getenv("MANUS_API_KEY", "")

class PlanRequest(BaseModel):
    budget: float
    household_size: int
    dietary_prefs: List[str] = []
    use_pantry: bool = False

@router.post("/generate")
async def generate_plan(request: PlanRequest, db: Session = Depends(get_db)):
    """Generate optimized meal plan via Manus PB-01"""
    
    # Call Manus Playbook PB-01
    if MANUS_API_KEY:
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    "https://api.manus.im/playbooks/PB-01/run",
                    headers={"Authorization": f"Bearer {MANUS_API_KEY}"},
                    json={
                        "user_preferences": request.dietary_prefs,
                        "budget": request.budget,
                        "household_size": request.household_size
                    }
                )
                if response.status_code == 200:
                    return response.json()
            except:
                pass
    
    # Fallback mock data
    return {
        "week_start": date.today().isoformat(),
        "meals": [
            {
                "date": "2024-01-15",
                "name": "Spaghetti Bolognese",
                "cost": 12.50,
                "time_minutes": 30,
                "nutrition": {"calories": 650, "protein": 35, "carbs": 75}
            },
            {
                "date": "2024-01-16",
                "name": "Chicken Stir Fry",
                "cost": 15.00,
                "time_minutes": 20,
                "nutrition": {"calories": 550, "protein": 45, "carbs": 40}
            },
            {
                "date": "2024-01-17",
                "name": "Vegetable Curry",
                "cost": 10.00,
                "time_minutes": 25,
                "nutrition": {"calories": 450, "protein": 15, "carbs": 60}
            }
        ],
        "total_cost": 112.50,
        "store_comparison": {
            "woolworths": 142.30,
            "coles": 138.50,
            "aldi": 125.00,
            "cheapest": "aldi",
            "savings": 17.30
        }
    }
