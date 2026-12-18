
from rag.retrieval import retrieve_chunks


query = "How can Agentic AI improve insurance claims processing?"

results = retrieve_chunks(query, k=5)

print("\nRETRIEVAL RESULTS")
print("-----------------")

if not results:

    print("No documents found in the knowledge base.")

else:

    for index, result in enumerate(results):

        print(f"\nResult {index + 1}")
        print(f"Source: {result['source']}")
        print(f"Distance: {result['distance']:.4f}")
        print(f"Content: {result['text']}")
