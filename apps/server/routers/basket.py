from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List
import redis
import json
import os

router = APIRouter()

redis_client = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=True
)

class BasketRequest(BaseModel):
    items: List[str]
    postcode: str = "3000"

@router.post("/compare")
async def compare_basket(request: BasketRequest):
    """Compare basket prices across stores"""
    
    # Check cache
    cache_key = f"basket:{request.postcode}:{','.join(sorted(request.items))}"
    cached = redis_client.get(cache_key)
    
    if cached:
        return json.loads(cached)
    
    # Calculate (mock data for now)
    comparison = {
        "woolworths": {
            "total": 142.30,
            "specials": 3,
            "loyalty_points": 142,
            "deep_link": f"https://www.woolworths.com.au/shop/search/products?searchTerm={','.join(request.items)}"
        },
        "coles": {
            "total": 138.50,
            "specials": 5,
            "loyalty_points": 277,
            "deep_link": f"https://www.coles.com.au/search?q={','.join(request.items)}"
        },
        "aldi": {
            "total": 125.00,
            "specials": 2,
            "loyalty_points": 0,
            "deep_link": "https://www.aldi.com.au/en/special-buys/"
        },
        "cheapest": "aldi",
        "savings": 17.30
    }
    
    # Cache for 1 hour
    redis_client.setex(cache_key, 3600, json.dumps(comparison))
    
    return comparison
