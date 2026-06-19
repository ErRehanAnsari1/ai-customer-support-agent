from app.rag.vector_store import (
    collection
)


class Retriever:

    @staticmethod
    def search(
        query: str
    ):

        results = collection.query(
            query_texts=[query],
            n_results=3
        )

        documents = results.get(
            "documents",
            [[]]
        )[0]

        return "\n\n".join(
            documents
        )