
from rag.embeddings import generate_embedding

text = "Artificial Intelligence can help insurance companies detect fraud."

embedding = generate_embedding(text)

print("\n===== EMBEDDING TEST =====")
print(f"Embedding dimensions: {len(embedding)}")
print(f"First 10 values: {embedding[:10]}")
