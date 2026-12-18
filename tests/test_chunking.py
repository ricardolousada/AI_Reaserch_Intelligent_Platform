
from rag.chunking import split_into_chunks

sample_text = """
Artificial Intelligence is transforming businesses.
Machine Learning enables systems to learn from data.

Agentic AI allows AI systems to perform tasks autonomously.

RAG combines information retrieval with Large Language Models.
"""

chunks = split_into_chunks(sample_text)

print(f"Number of chunks: {len(chunks)}")

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}:")
    print(chunk)
