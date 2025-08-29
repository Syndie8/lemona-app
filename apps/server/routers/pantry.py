from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from models.database import get_db
from models.pantry import PantryItem
from models.receipt import Receipt
from storage import get_storage
from tasks.ocr import process_receipt
from sqlalchemy.orm import Session
import uuid
from datetime import datetime

router = APIRouter()

@router.post("/receipt")
async def upload_receipt(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload receipt for OCR processing"""
    
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    storage = get_storage()
    
    # Generate unique key
    file_key = f"{uuid.uuid4()}.{file.filename.split('.')[-1]}"
    
    # Upload to storage
    storage_key = await storage.upload(
        bucket="receipts",
        key=file_key,
        file=file.file
    )
    
    # Create receipt record
    receipt = Receipt(
        user_id="test-user-id",  # Get from auth
        storage_key=storage_key
    )
    db.add(receipt)
    db.commit()
    
    # Queue OCR task
    process_receipt.delay(str(receipt.id))
    
    return {
        "receipt_id": str(receipt.id),
        "status": "processing",
        "message": "Receipt uploaded, processing items..."
    }

@router.get("/items")
async def get_pantry_items(db: Session = Depends(get_db)):
    """Get pantry items sorted by expiry"""
    
    items = db.query(PantryItem)\
        .filter_by(user_id="test-user-id")\
        .order_by(PantryItem.expires_on.asc())\
        .all()
    
    return {
        "items": [
            {
                "id": str(item.id),
                "label": item.label,
                "qty": item.qty,
                "expires_on": item.expires_on.isoformat() if item.expires_on else None,
                "days_until_expiry": (item.expires_on - datetime.now().date()).days if item.expires_on else None
            }
            for item in items
        ],
        "total": len(items)
    }

@router.post("/use-it-up")
async def use_it_up(db: Session = Depends(get_db)):
    """Generate recipes using expiring items"""
    
    # Get items expiring soon
    expiring_items = db.query(PantryItem)\
        .filter_by(user_id="test-user-id")\
        .order_by(PantryItem.expires_on.asc())\
        .limit(5)\
        .all()
    
    # This would call Manus PB-02
    return {
        "recipes": [
            {
                "name": "Leftover Frittata",
                "uses": ["eggs", "cheese", "vegetables"],
                "time_minutes": 20
            },
            {
                "name": "Stir Fry Medley",
                "uses": ["vegetables", "chicken", "rice"],
                "time_minutes": 15
            }
        ]
    }
