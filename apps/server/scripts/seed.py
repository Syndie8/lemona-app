#!/usr/bin/env python
"""Seed database with demo data"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.database import SessionLocal, engine, Base
from models.user import User
from models.profile import Profile
from models.recipe import Recipe
from passlib.context import CryptContext
import json

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        # Create test user
        test_user = User(
            email="test@lemona.app",
            password_hash=pwd_context.hash("test123")
        )
        db.add(test_user)
        db.flush()
        
        # Create profile
        profile = Profile(
            user_id=test_user.id,
            household_json={"size": 4, "members": ["Adult", "Adult", "Teen", "Child"]},
            dietary_flags=["vegetarian-friendly", "nut-free"],
            store_prefs=["woolworths", "coles", "aldi"],
            location="Melbourne, VIC",
            radius_km=5
        )
        db.add(profile)
        
        # Create sample recipes
        recipes = [
            {
                "title": "Spaghetti Bolognese",
                "time_min": 30,
                "nutrition": {"calories": 650, "protein": 35, "carbs": 75, "fat": 20},
                "allergens": ["gluten"],
                "tags": ["italian", "pasta", "family-friendly"]
            },
            {
                "title": "Chicken Stir Fry",
                "time_min": 20,
                "nutrition": {"calories": 550, "protein": 45, "carbs": 40, "fat": 15},
                "allergens": ["soy"],
                "tags": ["asian", "quick", "healthy"]
            },
            {
                "title": "Vegetable Curry",
                "time_min": 25,
                "nutrition": {"calories": 450, "protein": 15, "carbs": 60, "fat": 18},
                "allergens": [],
                "tags": ["vegetarian", "indian", "spicy"]
            }
        ]
        
        for recipe_data in recipes:
            recipe = Recipe(**recipe_data)
            db.add(recipe)
        
        db.commit()
        print("✅ Database seeded successfully!")
        print(f"Test user: test@lemona.app / test123")
        
    except Exception as e:
        print(f"❌ Seeding failed: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
