class VectorRetriever:

    @staticmethod
    def search(
        vector_db,
        question,
        top_k=4
    ):

        retriever = (
            vector_db.as_retriever(
                search_kwargs={
                    "k": top_k
                }
            )
        )

        return retriever.invoke(question)