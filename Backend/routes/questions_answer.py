from fastapi import APIRouter, Body, HTTPException
from transformers import pipeline
from pydantic import BaseModel
import os

router = APIRouter()

# Load QA pipeline
qa_pipeline = pipeline("question-answering", model="deepset/roberta-base-squad2")

class QARequest(BaseModel):
    filename: str
    question: str
    context: str = None

@router.post("/question-answer")
def question_answer(request: QARequest):
    context = request.context
    
    # If no context provided, try to load from file
    if not context and request.filename:
        text_file_path = f"Data/Uploads/{request.filename.replace('.pdf', '.txt')}"
        if os.path.exists(text_file_path):
            with open(text_file_path, 'r', encoding='utf-8') as f:
                context = f.read()
        else:
            raise HTTPException(status_code=404, detail="Text file not found. Please upload the PDF first.")
    
    if not context or not request.question:
        return {"answer": "Missing context or question.", "status": "error"}

    try:
        # Limit context size for the model (max 512 tokens)
        # For MVP, we'll use first 2000 characters
        context_chunk = context[:2000]
        result = qa_pipeline(question=request.question, context=context_chunk)
        return {
            "answer": result["answer"],
            "score": result["score"],
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"QA error: {str(e)}")