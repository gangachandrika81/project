from rag.hybrid_retriever import (
    HybridRetriever
)

class RetrieverManager:

    @staticmethod
    def retrieve_documents(
        vector_db,
        documents,
        question,
        k=4
    ):

        retrieved_docs = (
            HybridRetriever.search(
                vector_db=vector_db,
                documents=documents,
                question=question,
                top_k=k
            )
        )

        context = "\n\n".join([
            doc.page_content
            for doc in retrieved_docs
        ])

        return context