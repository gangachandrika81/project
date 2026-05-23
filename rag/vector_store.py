from langchain_community.vectorstores import (
    FAISS
)


class VectorStoreManager:

    @staticmethod
    def create_vector_store(
        documents,
        embeddings
    ):

        return FAISS.from_documents(
            documents,
            embeddings
        )