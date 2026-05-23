from rank_bm25 import BM25Okapi

class KeywordRetriever:

    @staticmethod
    def search(
        documents,
        question,
        top_k=4
    ):

        # Convert documents to text
        texts = [
            doc.page_content
            for doc in documents
        ]

        # Tokenize documents
        tokenized_docs = [
            text.split()
            for text in texts
        ]

        # Create BM25 index
        bm25 = BM25Okapi(tokenized_docs)

        # Tokenize query
        tokenized_query = question.split()

        # Get scores
        scores = bm25.get_scores(
            tokenized_query
        )

        # Rank documents
        ranked_docs = sorted(
            zip(documents, scores),
            key=lambda x: x[1],
            reverse=True
        )

        # Return top docs
        return [
            doc[0]
            for doc in ranked_docs[:top_k]
        ]