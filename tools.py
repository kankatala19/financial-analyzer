# tools.py

import os
from langchain_community.document_loaders import PyPDFLoader


class FinancialDocumentTool:

    @staticmethod
    def read_data_tool(path: str):

        if not os.path.exists(path):
            raise FileNotFoundError(f"File not found: {path}")

        loader = PyPDFLoader(path)
        documents = loader.load()

        full_text = []
        for doc in documents:
            content = doc.page_content.strip()
            content = content.replace("\n\n", "\n")
            full_text.append(content)

        return "\n".join(full_text)