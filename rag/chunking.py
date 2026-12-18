
import re

def split_into_chunks(
    text: str,
    chunk_size: int = 250,
    overlap: int = 40
) -> list[str]:
    """
    Split document text into chunks based on word count.
    Includes overlapping words between consecutive chunks.
    """

    # Normalize whitespace and remove excessive line breaks
    text = re.sub(r"\s+", " ", text).strip()

    # Split text into words
    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        # Move forward while preserving overlap
        start += chunk_size - overlap

    return chunks


