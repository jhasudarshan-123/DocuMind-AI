# AI Document Chatbot

A full-stack application that allows users to upload PDF documents and chat with them using AI powered by OpenAI's GPT models and RAG (Retrieval Augmented Generation).

## Features

- **PDF Upload**: Drag and drop or click to upload PDF documents
- **Document Processing**: Automatic text extraction and chunking using LangChain
- **Vector Storage**: Embeddings stored in Chroma vector database for efficient retrieval
- **AI Chat**: ChatGPT-like interface for asking questions about your documents
- **Source Citations**: AI responses include source document references with page numbers
- **Real-time Processing**: Live typing indicators and smooth user experience

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework for building APIs
- **LangChain**: Framework for building applications with LLMs
- **OpenAI API**: GPT models for intelligent responses
- **ChromaDB**: Vector database for storing document embeddings
- **PyPDF**: PDF text extraction library

### Frontend
- **React**: Modern JavaScript library for building user interfaces
- **TypeScript**: Type-safe JavaScript
- **Axios**: HTTP client for API requests
- **CSS3**: Modern styling with animations and responsive design

## Project Structure

```
ai-document-chatbot/
├── backend/
│   ├── main.py              # FastAPI server and endpoints
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── FileUpload.tsx    # PDF upload component
│   │   │   ├── ChatMessage.tsx    # Chat message display
│   │   │   └── ChatInput.tsx      # Chat input component
│   │   ├── App.tsx               # Main application component
│   │   └── App.css               # Application styles
│   ├── package.json
│   └── tsconfig.json
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- OpenAI API key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

5. Edit the `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
CHROMA_DB_PATH=./chroma_db
UPLOAD_DIR=./uploads
```

6. Start the backend server:
```bash
python main.py
```

The backend will be running on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will be running on `http://localhost:3000`

## Usage

1. **Upload a Document**: 
   - Open the application in your browser
   - Drag and drop a PDF file or click to select one
   - Wait for the document to be processed

2. **Chat with Your Document**:
   - Once uploaded, you can ask questions about the document
   - Type your question in the chat input and press Enter
   - The AI will respond with answers based on the document content
   - Each response includes source citations with page numbers

3. **Features**:
   - Real-time typing indicators
   - Message history
   - Source document references
   - Responsive design for mobile devices

## API Endpoints

### POST /upload
Upload and process a PDF document.

**Request**: `multipart/form-data`
- `file`: PDF file

**Response**:
```json
{
  "message": "PDF uploaded and processed successfully",
  "file_id": "uuid",
  "filename": "document.pdf"
}
```

### POST /chat
Send a chat message to the AI.

**Request**:
```json
{
  "question": "What is this document about?"
}
```

**Response**:
```json
{
  "answer": "This document discusses...",
  "source_documents": [
    {
      "content": "Document excerpt...",
      "page": 1
    }
  ]
}
```

### GET /health
Check the health status of the server.

**Response**:
```json
{
  "status": "healthy",
  "document_loaded": true
}
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |
| `CHROMA_DB_PATH` | Path to Chroma database | No (default: ./chroma_db) |
| `UPLOAD_DIR` | Temporary upload directory | No (default: ./uploads) |

## Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure the backend CORS settings include your frontend URL
2. **OpenAI API Errors**: Verify your API key is valid and has sufficient credits
3. **PDF Processing Errors**: Some PDFs may be password-protected or corrupted
4. **Memory Issues**: Large PDFs may require more RAM for processing

### Performance Tips

- For large documents, consider increasing the chunk size in `main.py`
- Use a GPU-enabled environment for faster embedding generation
- Clear the Chroma database periodically if processing many documents

## Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Building for Production

```bash
# Frontend
cd frontend
npm run build

# Backend (use production server like gunicorn)
cd backend
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

## License

This project is licensed under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

If you encounter any issues or have questions, please open an issue on the GitHub repository.
