# agents.py

import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM

# Gemini LLM Configuration (via LiteLLM)
llm = LLM(
    model=os.getenv("MODEL_NAME", "gemini/gemini-2.5-flash"),
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=float(os.getenv("TEMPERATURE", 0.1))
)

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Provide structured financial analysis strictly based on document_content and user query.",
    backstory="Professional financial analyst specializing in earnings reports and risk analysis.",
    verbose=False,
    memory=False,
    llm=llm,
    max_iter=3,
    allow_delegation=False
)

verifier = Agent(
    role="Financial Document Validator",
    goal="Determine whether document_content represents a legitimate financial report.",
    backstory="Expert in validating corporate financial filings.",
    verbose=False,
    memory=False,
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

risk_assessor = Agent(
    role="Financial Risk Analyst",
    goal="Identify material financial and operational risks strictly from document_content.",
    backstory="Specialist in liquidity risk, margin compression, and macroeconomic exposure.",
    verbose=False,
    memory=False,
    llm=llm,
    max_iter=3,
    allow_delegation=False
)