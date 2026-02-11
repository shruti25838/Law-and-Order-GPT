from fastapi import APIRouter, Body, HTTPException
from transformers import pipeline
from pydantic import BaseModel
import os

router = APIRouter()

# Load summarization pipeline (you can switch to a legal-specific model later)
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

class SummarizeRequest(BaseModel):
    filename: str
    text: str = None

@router.post("/summarize")
def summarize_text(request: SummarizeRequest):
    text = request.text
    
    # If no text provided, try to load from file
    if not text and request.filename:
        text_file_path = f"Data/Uploads/{request.filename.replace('.pdf', '.txt')}"
        if os.path.exists(text_file_path):
            with open(text_file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        else:
            raise HTTPException(status_code=404, detail="Text file not found. Please upload the PDF first.")
    
    if not text or len(text) < 50:
        return {"summary": "Text too short to summarize.", "status": "error"}
    
    try:
        # Chunk text if it's too long (max 1024 tokens for this model)
        # For MVP, we'll just take first 1000 characters
        text_chunk = text[:1000]
        summary = summarizer(text_chunk, max_length=150, min_length=30, do_sample=False)
        
        return {
            "summary": summary[0]['summary_text'],
            "status": "success",
            "text_length": len(text)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Summarization error: {str(e)}")