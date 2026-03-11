from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import shutil
from typing import List
import uuid
from dotenv import load_dotenv
import openai
from pypdf import PdfReader

load_dotenv()

app = FastAPI(title="AI Document Chatbot", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Global variables to store document content
document_content = ""
document_filename = ""

# Configure OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from PDF file"""
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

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
        
        # Create a prompt that includes the document context
        prompt = f"""Based on the following document content, please answer the question. 
        If the answer is not found in the document, say "I cannot find the answer in the provided document."

        Document Content:
        {document_content[:4000]}  # Limit to first 4000 characters to avoid token limits

        Question: {question}

        Please provide a concise answer based on the document content above."""

        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers questions based on provided documents."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.3
        )
        
        answer = response.choices[0].message.content
        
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
