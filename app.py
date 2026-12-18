
import streamlit as st

from services.llm_client import client, OPENROUTER_MODEL
from services.document_service import extract_text

from rag.chunking import split_into_chunks
from rag.ingestion import store_chunks
from rag.retrieval import retrieve_chunks


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Research Intelligence Platform",
    page_icon="🔎",
    layout="wide"
)


# ==================================================
# 2. APPLICATION TITLE
# ==================================================

st.title("AI Research Intelligence Platform")

st.caption(
    "Your AI-powered research assistant, "
    "powered by RAG, ChromaDB and Qwen."
)


# ==================================================
# 3. INITIALIZE SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()


# ==================================================
# 4. SIDEBAR - NAVIGATION AND KNOWLEDGE BASE
# ==================================================

with st.sidebar:

    st.header("Navigation")

    st.write("Research Assistant")

    st.divider()

    st.subheader("Knowledge Base")

    upload_file = st.file_uploader(
        "Upload a document",
        type=["pdf", "docx", "txt"]
    )

    st.divider()

    st.write("Research Reports")


# ==================================================
# 5. DOCUMENT PROCESSING AND INGESTION
# ==================================================

if upload_file is not None:

    if upload_file.name not in st.session_state.processed_files:

        st.subheader("Document Preview")

        try:

            # Extract document text
            extracted_text = extract_text(upload_file)

            if not extracted_text.strip():

                st.warning(
                    "No readable text found in this document."
                )

            else:

                # Split document into chunks
                chunks = split_into_chunks(extracted_text)

                # Generate embeddings and store in ChromaDB
                with st.spinner(
                    "Generating embeddings and indexing document..."
                ):

                    number_of_chunks = store_chunks(
                        chunks,
                        upload_file.name
                    )

                # Mark document as processed
                st.session_state.processed_files.add(
                    upload_file.name
                )

                st.success(
                    "Document successfully indexed!"
                )

                st.write(
                    f"**Document:** {upload_file.name}"
                )

                st.write(
                    f"**Number of chunks indexed:** {number_of_chunks}"
                )

                # Preview extracted text
                with st.expander("Preview extracted text"):

                    st.text_area(
                        "Extracted Text",
                        extracted_text,
                        height=300
                    )

        except Exception as error:

            st.error(
                f"Document processing failed: {error}"
            )

    else:

        st.info(
            "This document has already been processed in this session."
        )


# ==================================================
# 6. DISPLAY CONVERSATION HISTORY
# ==================================================

st.subheader("Research Assistant")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==================================================
# 7. CHAT INPUT
# ==================================================

user_input = st.chat_input(
    "Ask me anything about your research documents..."
)


# ==================================================
# 8. RAG + QWEN RESPONSE GENERATION
# ==================================================

if user_input:

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user question
    with st.chat_message("user"):

        st.markdown(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner(
            "Searching knowledge base and generating answer..."
        ):

            try:

                # ------------------------------------------
                # 8.1 RETRIEVE RELEVANT DOCUMENT CHUNKS
                # ------------------------------------------

                retrieved_results = retrieve_chunks(
                    user_input,
                    k=5
                )

                # ------------------------------------------
                # 8.2 BUILD CONTEXT
                # ------------------------------------------

                if retrieved_results:

                    context = "\n\n".join(
                        [
                            f"Source: {item['source']}\n"
                            f"Content: {item['text']}"
                            for item in retrieved_results
                        ]
                    )

                else:

                    context = (
                        "No relevant information was found "
                        "in the knowledge base."
                    )

                # ------------------------------------------
                # 8.3 BUILD SYSTEM PROMPT
                # ------------------------------------------

                system_prompt = f"""
You are a professional AI research assistant.

Your task is to answer the user's questions using the
retrieved context provided below.

Instructions:

1. Prioritize information from the retrieved documents.
2. Do not invent facts or sources.
3. Cite the source filename when using document information.
4. If the context does not contain the answer,
   clearly communicate this.
5. You may provide additional general knowledge,
   but clearly distinguish it from document-based information.
6. Provide clear, structured and professional answers.

RETRIEVED CONTEXT:

{context}
"""

                # ------------------------------------------
                # 8.4 PREPARE CONVERSATION HISTORY
                # ------------------------------------------

                messages = [
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    *st.session_state.messages
                ]

                # ------------------------------------------
                # 8.5 CALL QWEN THROUGH OPENROUTER
                # ------------------------------------------

                response = client.chat.completions.create(

                    model=OPENROUTER_MODEL,

                    messages=messages,

                    max_tokens=500
                )

                # ------------------------------------------
                # 8.6 EXTRACT ANSWER
                # ------------------------------------------

                answer = response.choices[0].message.content

                if not answer:
                    raise ValueError(
                        "The model returned an empty response."
                    )

                st.markdown(answer)

                # ------------------------------------------
                # 8.7 DISPLAY RETRIEVED SOURCES
                # ------------------------------------------

                if retrieved_results:

                    with st.expander(
                        "Sources retrieved from knowledge base"
                    ):

                        for index, item in enumerate(
                            retrieved_results
                        ):

                            st.markdown(
                                f"**Source {index + 1}: "
                                f"{item['source']}**"
                            )

                            st.caption(
                                f"Distance: {item['distance']:.4f}"
                            )

                            st.write(item["text"])

                            st.divider()

                else:

                    st.info(
                        "No relevant documents were retrieved "
                        "for this question."
                    )

                # ------------------------------------------
                # 8.8 SAVE ASSISTANT RESPONSE
                # ------------------------------------------

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(
                    f"Error generating response: {error}"
                )


