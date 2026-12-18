# AI Research Intelligence Platform

A local research assistant that answers questions from your own documents. Upload a PDF, Word file, or text file, and the app indexes it with retrieval-augmented generation (RAG). Questions are answered by a model on [OpenRouter](https://openrouter.ai/), using the most relevant passages from that index.

## How it works

1. **Extract.** Text is read from `.pdf`, `.docx`, or `.txt` uploads.
2. **Chunk.** The text is split into overlapping word windows (250 words, 40-word overlap).
3. **Embed.** Each chunk is embedded locally with `sentence-transformers/all-MiniLM-L6-v2`.
4. **Store.** Chunks, embeddings, and source filenames are saved in a persistent ChromaDB collection (`chroma_db/`, collection `research_knowledge_local`).
5. **Retrieve.** A question is embedded the same way, and the five closest chunks are fetched.
6. **Answer.** Those chunks are passed to the OpenRouter model as context. The reply cites the source filename and shows the retrieved passages.

Uploading the same filename again in one browser session is skipped. A new session can re-index that file; chunk ids are `{filename}_{index}`, so a re-index updates the existing chunks.

## Project layout

```
app.py                     Streamlit UI
services/document_service.py   PDF, DOCX, and TXT extraction
services/llm_client.py         OpenRouter client
rag/chunking.py            Word-based chunking
rag/embeddings.py          Local embedding model
rag/ingestion.py           Write chunks to ChromaDB
rag/retrieval.py           Similarity search
tests/                     Checks for chunking, embeddings, ingestion, and retrieval
```

## Requirements

- Python 3.11+
- An [OpenRouter](https://openrouter.ai/) API key

Install the libraries the app imports:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install streamlit openai python-dotenv pypdf python-docx chromadb sentence-transformers
```

The embedding model is downloaded from Hugging Face the first time a document is indexed or a question is asked.

## Configuration

Create a `.env` file in the project root. Do not commit it.

```
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=the_model_id_from_openrouter
```

`OPENROUTER_MODEL` is the model id OpenRouter should call (for example a Qwen model). The app reads both values at startup and exits if the API key is missing.

## Run

```powershell
streamlit run app.py
```

Use **Knowledge Base** in the sidebar to upload a document, then ask a question in the chat.

## Tests

```powershell
python -m pytest tests/test_chunking.py tests/test_embeddings.py tests/test_ingestion.py tests/test_retrieval.py
```

`tests/test_openrouter.py` calls the live API and prints a short completion. Run it only when `.env` is set:

```powershell
python tests/test_openrouter.py
```
