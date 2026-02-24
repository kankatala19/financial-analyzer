# 📊 Financial Document Analyzer

### Multi-Agent AI System using CrewAI + FastAPI

A production-ready AI-powered financial document analysis system that
processes corporate financial reports (PDFs) and generates structured
financial analysis and risk assessments using a multi-agent
architecture.

------------------------------------------------------------------------

# 🚀 Project Overview

This system allows users to upload financial documents such as:

-   Quarterly earnings reports
-   Annual reports (10-K)
-   Quarterly filings (10-Q)
-   Investor updates
-   Corporate financial statements

The system then:

1.  ✅ Validates the document\
2.  ✅ Performs structured financial analysis\
3.  ✅ Identifies key financial risks\
4.  ✅ Returns a professional analytical summary

Built using: - CrewAI (v0.130.0) - OpenAI API - FastAPI - PyPDFLoader
(LangChain Community)

------------------------------------------------------------------------

# 🧠 Architecture

Client → FastAPI → PDF Upload → Text Extraction → CrewAI Agents →
Structured Output

Agents: 1. Document Validator\
2. Financial Analyst\
3. Risk Assessor

------------------------------------------------------------------------

# 🐛 Bugs Found & Fixes Applied

### 1️⃣ Undefined LLM

Original: llm = llm

Fix: Proper LLM initialization using environment variables.

### 2️⃣ Hallucination Prompts

Original prompts encouraged fabricated URLs and exaggerated analysis.\
Fix: Rewritten prompts to enforce document grounding and deterministic
outputs.

### 3️⃣ Task Name Conflict

Route function conflicted with task object name.\
Fix: Renamed API route function.

### 4️⃣ File Not Passed to Crew

PDF content was not passed to agents.\
Fix: Extracted document text before Crew kickoff.

### 5️⃣ Undefined PDF Loader

Replaced undefined Pdf() with PyPDFLoader.

### 6️⃣ Dependency Cleanup

Removed unused Google Cloud & telemetry libraries. Reduced to minimal
production-safe dependencies.

------------------------------------------------------------------------

# ⚙️ Setup Instructions

## 1️⃣ Clone Repository

git clone
https://github.com/your-username/financial-document-analyzer.git\
cd financial-document-analyzer

## 2️⃣ Create Virtual Environment

python -m venv venv

Activate:

Windows: venv`\Scripts`{=tex}`\activate`{=tex}

Mac/Linux: source venv/bin/activate

## 3️⃣ Install Dependencies

pip install -r requirements.txt

## 4️⃣ Configure Environment Variables

Create `.env` file:

OPENAI_API_KEY=your_openai_api_key\
OPENAI_MODEL_NAME=gpt-4o-mini\
OPENAI_TEMPERATURE=0.1\
ENV=production

## 5️⃣ Run Application

uvicorn main:app --reload

Server runs at: http://127.0.0.1:8000

------------------------------------------------------------------------

# 📡 API Documentation

## GET /

Health check endpoint.

## POST /analyze

Request type: multipart/form-data

Fields: - file (PDF) --- Required - query (String) --- Optional

Example:

curl -X POST "http://127.0.0.1:8000/analyze"\
-F "file=@TSLA-Q2-2025-Update.pdf"\
-F "query=Analyze revenue trends and risk exposure"

------------------------------------------------------------------------

# 📊 Output Structure

-   Executive Summary
-   Revenue Analysis
-   Profitability Analysis
-   Cash Flow Analysis
-   Operational Highlights
-   Balanced Investment Insight
-   Structured Risk Assessment

------------------------------------------------------------------------

# 🔐 Design Principles

-   Deterministic temperature (0.1)
-   Strict document grounding
-   No fabricated URLs
-   No speculative financial advice
-   Sequential multi-agent execution
-   Clean dependency footprint

------------------------------------------------------------------------

# 🔮 Future Improvements

-   RAG integration
-   Financial ratio extraction
-   JSON structured responses
-   Docker containerization
-   Rate limiting

