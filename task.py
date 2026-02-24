# task.py

from crewai import Task
from agents import financial_analyst, verifier, risk_assessor


verify_document = Task(
    description="""
    Using document_content, determine whether this is a legitimate financial report.
    Look for revenue figures, income statements, balance sheets, or cash flow data.
    Respond YES or NO with short explanation.
    """,
    expected_output="""
    Validation Result:
    - YES or NO
    - Brief explanation
    """,
    agent=verifier,
    async_execution=False
)


analyze_financial_document = Task(
    description="""
    Using ONLY document_content and query:

    Provide structured analysis including:
    1. Executive Summary
    2. Revenue Analysis
    3. Profitability Analysis
    4. Cash Flow Analysis
    5. Operational Highlights
    6. Balanced Investment Insight

    Do not fabricate information.
    """,
    expected_output="""
    Structured Financial Analysis:
    Executive Summary:
    Revenue Analysis:
    Profitability Analysis:
    Cash Flow Analysis:
    Operational Highlights:
    Balanced Investment Insight:
    """,
    agent=financial_analyst,
    async_execution=False
)


risk_analysis_task = Task(
    description="""
    Based strictly on document_content identify:

    - Revenue Risk
    - Margin Risk
    - Liquidity Risk
    - Capital Expenditure Risk
    - Macroeconomic/Regulatory Risk

    Categorize each as Low, Moderate, or High.
    """,
    expected_output="""
    Structured Risk Assessment:
    Revenue Risk:
    Margin Risk:
    Liquidity Risk:
    CapEx Risk:
    External Risk:
    """,
    agent=risk_assessor,
    async_execution=False
)