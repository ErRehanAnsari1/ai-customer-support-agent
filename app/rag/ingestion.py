import os

from app.rag.vector_store import (
    collection
)


def ingest_knowledge():

    knowledge_path = "knowledge_base"

    document_id = 1

    for file_name in os.listdir(
        knowledge_path
    ):

        if file_name.endswith(".txt"):

            file_path = os.path.join(
                knowledge_path,
                file_name
            )

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

                collection.add(
                    documents=[content],
                    ids=[str(document_id)],
                    metadatas=[
                        {
                            "source": file_name
                        }
                    ]
                )

                document_id += 1

    print(
        "Knowledge Base Ingested Successfully"
    )


if __name__ == "__main__":

    ingest_knowledge()