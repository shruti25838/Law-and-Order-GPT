from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
from datetime import datetime
import PyPDF2

router = APIRouter(prefix="/upload-pdf", tags=["Upload PDF"])

UPLOAD_FOLDER = "Data/Uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF file"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error extracting text: {str(e)}")

@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    # Save file
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Extract text from PDF
    try:
        extracted_text = extract_text_from_pdf(file_path)
        
        # Save extracted text
        text_file_path = file_path.replace('.pdf', '.txt')
        with open(text_file_path, 'w', encoding='utf-8') as text_file:
            text_file.write(extracted_text)
        
        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "path": file_path,
            "text_extracted": len(extracted_text) > 0,
            "text_length": len(extracted_text),
            "upload_time": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "message": "File uploaded but text extraction failed",
            "filename": file.filename,
            "path": file_path,
            "error": str(e)
        }