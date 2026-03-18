from fastapi import APIRouter, UploadFile, File
from app.services.parser import extract_text_from_file

router = APIRouter(prefix="/resume", tags=["Resume"])

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    content = await file.read()
    
    text = extract_text_from_file(file.filename, content)
    
    return {
        "filename": file.filename,
        "extracted_text": text[:1000]  # preview only
    }