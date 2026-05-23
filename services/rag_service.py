from rag.loader import Loader

from rag.splitter import Splitter

from rag.embeddings import (
    EmbeddingManager
)

from rag.vector_store import (
    VectorStoreManager
)


class RAGService:

    @staticmethod
    def process_documents(
        temp_paths
    ):

        # -----------------------------------
        # LOAD DOCUMENTS
        # -----------------------------------
        docs = Loader.load_documents(
            temp_paths
        )

        # -----------------------------------
        # SPLIT DOCUMENTS
        # -----------------------------------
        documents = (
            Splitter.split_documents(
                docs
            )
        )

        # -----------------------------------
        # LOAD EMBEDDINGS
        # -----------------------------------
        embeddings = (
            EmbeddingManager
            .load_embeddings()
        )

        # -----------------------------------
        # CREATE VECTOR STORE
        # -----------------------------------
        vector_db = (
            VectorStoreManager
            .create_vector_store(
                documents,
                embeddings
            )
        )

        # -----------------------------------
        # RETURN BOTH
        # -----------------------------------
        return vector_db, documents