from llm.llm_factory import LLMFactory

from llm.prompt_builder import PromptBuilder

from services.retriever_manager import (
    RetrieverManager
)

from langchain_core.output_parsers import (
    StrOutputParser
)


class ChatService:

    @staticmethod
    def generate_response(
        vector_db,
        documents,
        question,
        history
    ):

        # ------------------------------------------
        # LOAD LLM
        # ------------------------------------------
        llm = LLMFactory.create_llm()

        # ------------------------------------------
        # RETRIEVE CONTEXT
        # ------------------------------------------
        context = (
            RetrieverManager.retrieve_documents(
                vector_db=vector_db,
                documents=documents,
                question=question,
                k=4
            )
        )

        # ------------------------------------------
        # BUILD PROMPT
        # ------------------------------------------
        prompt = (
            PromptBuilder.build_rag_prompt()
        )

        # ------------------------------------------
        # CREATE CHAIN
        # ------------------------------------------
        chain = (
            prompt
            | llm
            | StrOutputParser()
        )

        # ------------------------------------------
        # STREAM RESPONSE
        # ------------------------------------------
        return chain.stream({
            "history": history,
            "context": context,
            "question": question
        })