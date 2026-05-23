from rag.vector_retriever import (
    VectorRetriever
)

from rag.keyword_retriever import (
    KeywordRetriever
)

class HybridRetriever:

    @staticmethod
    def search(
        vector_db,
        documents,
        question,
        top_k=4
    ):

        # Vector search
        vector_results = (
            VectorRetriever.search(
                vector_db,
                question,
                top_k
            )
        )

        # Keyword search
        keyword_results = (
            KeywordRetriever.search(
                documents,
                question,
                top_k
            )
        )

        # Combine results
        combined_docs = (
            vector_results
            + keyword_results
        )

        # Remove duplicates
        unique_docs = []

        seen = set()

        for doc in combined_docs:

            content = doc.page_content

            if content not in seen:

                seen.add(content)

                unique_docs.append(doc)

        return unique_docs[:top_k]