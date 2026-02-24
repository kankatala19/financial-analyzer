# main.py

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid

from crewai import Crew, Process
from agents import financial_analyst, verifier, risk_assessor
from task import verify_document, analyze_financial_document, risk_analysis_task
from tools import FinancialDocumentTool

app = FastAPI(title="Financial Document Analyzer")


def run_crew(query: str, file_path: str):

    document_content = FinancialDocumentTool.read_data_tool(file_path)

    crew = Crew(
        agents=[verifier, financial_analyst, risk_assessor],
        tasks=[verify_document, analyze_financial_document, risk_analysis_task],
        process=Process.sequential,
        verbose=False
    )

    result = crew.kickoff(
        inputs={
            "query": query,
            "document_content": document_content
        }
    )

    return result


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document")
):

    file_id = str(uuid.uuid4())
    file_path = f"data/{file_id}.pdf"

    try:
        os.makedirs("data", exist_ok=True)

        with open(file_path, "wb") as f:
            f.write(await file.read())

        result = run_crew(query=query.strip(), file_path=file_path)

        return {
            "status": "success",
            "analysis": str(result)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)