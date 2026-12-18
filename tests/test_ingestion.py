
from rag.ingestion import store_chunks

sample_chunks = [
    "AI can help insurance companies detect fraud.",
    "Machine learning can identify suspicious claims.",
    "Agentic AI can automate insurance workflows."
]

number_of_chunks = store_chunks(
    sample_chunks,
    "test_insurance.txt"
)

print(f"Successfully stored {number_of_chunks} chunks.")
