from chromadb import PersistentClient

CHROMA_PATH = "chroma_db"

client = PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_or_create_collection(
    name="support_knowledge"
)