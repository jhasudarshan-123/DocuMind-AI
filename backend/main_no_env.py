from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import shutil
from typing import List
import uuid
import openai
from pypdf import PdfReader

app = FastAPI(title="AI Document Chatbot", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Global variables to store document content
document_content = ""
document_filename = ""

# Configure OpenAI - you'll need to set this
# openai.api_key = "your-openai-api-key-here"

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from PDF file with error handling"""
    try:
        reader = PdfReader(file_path, strict=False)
        text = ""
        for page in reader.pages:
            try:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            except Exception as e:
                print(f"Warning: Could not extract text from page: {e}")
                continue
        return text
    except Exception as e:
        raise Exception(f"PDF processing error: {str(e)}. The PDF file may be corrupted or not a valid PDF format.")

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global document_content, document_filename
    
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.pdf")
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        document_content = extract_text_from_pdf(file_path)
        document_filename = file.filename
        
        # Clean up the uploaded file
        os.remove(file_path)
        
        return JSONResponse(content={
            "message": "PDF uploaded and processed successfully",
            "file_id": file_id,
            "filename": file.filename
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")

@app.post("/chat")
async def chat(query: dict):
    global document_content
    
    if not document_content:
        raise HTTPException(status_code=400, detail="No document has been uploaded yet")
    
    try:
        question = query.get("question")
        if not question:
            raise HTTPException(status_code=400, detail="Question is required")
        
        # For demo purposes, return a mock response without OpenAI
        # You'll need to configure your OpenAI API key to get real AI responses
        answer = f"This is a demo response. I can see you asked: '{question}'. The document contains {len(document_content)} characters of text. To get real AI responses, please configure your OpenAI API key in the backend."
        
        return JSONResponse(content={
            "answer": answer,
            "source_documents": [
                {
                    "content": document_content[:200] + "..." if len(document_content) > 200 else document_content,
                    "page": 1
                }
            ]
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat request: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "document_loaded": bool(document_content)}

@app.get("/")
async def root():
    return {"message": "AI Document Chatbot API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
