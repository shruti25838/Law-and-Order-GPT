# Law & Order: GPT

An intelligent AI-powered web application for analyzing legal documents and generating smart arguments.

## Features

- **PDF Upload**: Upload legal documents in PDF format
- **AI Summarization**: Get intelligent summaries of legal cases
- **Smart Q&A**: Ask context-aware questions about your documents
- **Modern UI**: Beautiful, responsive interface built with React and Tailwind CSS

## Architecture

### Frontend
- **React** with TypeScript
- **Tailwind CSS** for styling
- **Vite** for build tooling
- Deployed on **Render**

### Backend
- **FastAPI** (Python)
- **Simple AI Processing** (extractive summarization and keyword-based Q&A)
- **PDF Text Extraction** with PyPDF2
- Deployed on **Render**

## Project Structure

```
Law-and-Order-GPT/
├── Frontend/                 # React frontend application
│   ├── src/
│   │   ├── app.tsx          # Main app component
│   │   ├── uploadbox.tsx    # PDF upload component
│   │   ├── QuestionAnswer.tsx # Q&A interface
│   │   └── SummaryViewer.tsx # Summary display
│   ├── package.json
│   └── vite.config.ts
├── Backend/                  # FastAPI backend
│   ├── main.py              # FastAPI app
│   ├── routes/              # API endpoints
│   │   ├── upload_pdf.py    # PDF upload handler
│   │   ├── summarize.py     # AI summarization
│   │   └── questions_answer.py # Q&A processing
│   └── requirements.txt
└── README.md
```

## Local Development

### Backend Setup
```bash
cd Backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Setup
```bash
cd Frontend
npm install
npm run dev
```

## Live Application

- **Frontend**: [https://legallens-ai-frontend.onrender.com](https://legallens-ai-frontend.onrender.com)
- **Backend**: [https://legallens-ai-backend.onrender.com](https://legallens-ai-backend.onrender.com)
- **GitHub**: [https://github.com/shruti25838/Law-and-Order-GPT](https://github.com/shruti25838/Law-and-Order-GPT)

## Usage

1. **Upload PDF**: Select and upload a legal document
2. **Get Summary**: Receive an AI-generated summary
3. **Ask Questions**: Ask specific questions about the document content
4. **Smart Insights**: Get intelligent answers based on document analysis

## Technologies Used

- **Frontend**: React, TypeScript, Tailwind CSS, Vite
- **Backend**: FastAPI, Python, PyPDF2
- **Deployment**: Render
- **Version Control**: Git, GitHub

## License

This project is open source and available under the MIT License.

---

**Law & Order: GPT** - Making legal document analysis intelligent and accessible.
