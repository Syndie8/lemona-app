from fastapi import FastAPI, HTTPException, Depends, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import redis
import os
from dotenv import load_dotenv
from routers import auth, plan, pantry, basket, catalogue, health, entitlements
from models.database import engine, Base

load_dotenv()

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Lemona API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Redis
redis_client = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=True
)

# Security
security = HTTPBearer()

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(plan.router, prefix="/plan", tags=["plan"])
app.include_router(pantry.router, prefix="/pantry", tags=["pantry"])
app.include_router(basket.router, prefix="/basket", tags=["basket"])
app.include_router(catalogue.router, prefix="/catalogue", tags=["catalogue"])
app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(entitlements.router, prefix="/entitlements", tags=["entitlements"])

@app.get("/")
def root():
    return {
        "message": "Lemona API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health-check")
def health_check():
    try:
        # Check Redis
        redis_client.ping()
        return {"status": "healthy", "redis": "connected"}
    except:
        raise HTTPException(status_code=503, detail="Service unhealthy")
