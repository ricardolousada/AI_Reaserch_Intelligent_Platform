
import chromadb
from rag.embeddings import generate_embedding


def store_chunks(chunks, source):
    """Stores document chunks and embeddings in ChromaDB."""

    db = chromadb.PersistentClient(path="chroma_db")

    collection = db.get_or_create_collection(
        name="research_knowledge_local"
    )

    for index, chunk in enumerate(chunks):

        embedding = generate_embedding(chunk)

        collection.upsert(
            ids=[f"{source}_{index}"],
            documents=[chunk],
            embeddings=[embedding],
            metadatas=[{
                "source": source,
                "chunk_index": index
            }]
        )

    return len(chunks)
