from langchain_core.prompts import ChatPromptTemplate

class PromptBuilder:

    @staticmethod
    def build_rag_prompt():
        return ChatPromptTemplate.from_template(
            """
You are a helpful AI assistant.

Previous Conversation:
{history}

PDF Context:
{context}

Question:
{question}

Answer accurately.
"""
        )
