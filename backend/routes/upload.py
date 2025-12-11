from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List, Dict, Any
import json

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Dummy implementation - in a real app, this would process the file
    # For now, return a static response as specified
    return {
        "portfolio": [
            {"asset": "AAPL", "qty": 10, "value": 2000},
            {"asset": "TSLA", "qty": 5, "value": 1200}
        ]
    }
