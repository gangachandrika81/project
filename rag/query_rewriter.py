from langchain_core.prompts import (
    ChatPromptTemplate
)

from llm.llm_factory import LLMFactory

class QueryRewriter:

    @staticmethod
    def rewrite_query(
        question,
        history
    ):

        llm = LLMFactory.create_llm()

        prompt_template = """Rewrite the user question
using chat history.

Chat History:
{history}

Question:
{question}

Rewritten Question:"""

        prompt = ChatPromptTemplate.from_template(prompt_template)

        chain = prompt | llm

        response = chain.invoke({
            "history": history,
            "question": question
        })

        return response.content