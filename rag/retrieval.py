
import chromadb

from rag.embeddings import generate_embedding


def retrieve_chunks(query: str, k: int = 5) -> list[dict]:
    """
    Retrieve the most relevant document chunks from ChromaDB.
    """

    # Connect to the persistent ChromaDB database
    db = chromadb.PersistentClient(path="chroma_db")

    # Access the same collection used during ingestion
    collection = db.get_or_create_collection(
        name="research_knowledge_local"
    )

    # Check whether the knowledge base contains documents
    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    # Generate an embedding for the user's question
    query_embedding = generate_embedding(query)

    # Search for the most relevant chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(k, total_chunks)
    )

    # Extract the retrieved information
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    retrieved_results = []

    for index, document in enumerate(documents):

        result = {
            "text": document,
            "source": metadatas[index]["source"],
            "distance": distances[index]
        }

        retrieved_results.append(result)

    return retrieved_results
