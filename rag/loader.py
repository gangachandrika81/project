from langchain_community.document_loaders import (
    PyPDFLoader
)


class Loader:

    @staticmethod
    def load_documents(
        temp_paths
    ):

        all_docs = []

        for path in temp_paths:

            loader = PyPDFLoader(path)

            docs = loader.load()

            all_docs.extend(docs)

        return all_docs