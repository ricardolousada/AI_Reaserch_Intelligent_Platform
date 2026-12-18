
from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def generate_embedding(text: str) -> list[float]:
    """Generate a local embedding for a text."""

    embedding = model.encode(text)

    return embedding.tolist()
