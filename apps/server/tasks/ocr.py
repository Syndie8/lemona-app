from worker import celery_app
import pytesseract
from PIL import Image
import io
from models.database import SessionLocal
from models.pantry import PantryItem
from models.receipt import Receipt
from storage import get_storage
import json
from datetime import datetime, timedelta

@celery_app.task
def process_receipt(receipt_id: str):
    """OCR process receipt and extract items"""
    db = SessionLocal()
    storage = get_storage()
    
    try:
        receipt = db.query(Receipt).filter_by(id=receipt_id).first()
        if not receipt:
            return {"error": "Receipt not found"}
        
        # Get image from storage
        signed_url = storage.get_signed_url(
            "receipts",
            receipt.storage_key,
            expires_in=300
        )
        
        # Download and OCR
        # In production, download from signed_url
        # For now, mock the OCR result
        ocr_text = "WOOLWORTHS\nMILK 2L $3.50\nBREAD $2.80\nCHICKEN 1KG $12.00"
        
        # Parse items (simplified)
        items = []
        for line in ocr_text.split('\n')[1:]:  # Skip store name
            parts = line.rsplit(' $', 1)
            if len(parts) == 2:
                name, price = parts
                items.append({
                    "name": name,
                    "price": float(price),
                    "qty": 1,
                    "expiry_days": 7 if "MILK" in name else 5
                })
        
        # Save to pantry
        for item in items:
            pantry_item = PantryItem(
                user_id=receipt.user_id,
                label=item["name"],
                qty=item["qty"],
                expires_on=datetime.now() + timedelta(days=item["expiry_days"]),
                source="receipt"
            )
            db.add(pantry_item)
        
        # Update receipt
        receipt.extracted_json = items
        receipt.processed_at = datetime.now()
        db.commit()
        
        return {"success": True, "items_count": len(items)}
        
    except Exception as e:
        return {"error": str(e)}
    finally:
        db.close()
