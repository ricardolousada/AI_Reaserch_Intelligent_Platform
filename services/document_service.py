from pypdf import PdfReader
from docx import Document
from pathlib import Path

def extract_text(uploaded_file):

    extention = Path(uploaded_file.name).suffix.lower()

    if extention == ".pdf":
        reader = PdfReader(uploaded_file)
        full_text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return full_text
    
    elif extention == ".docx":
        doc = Document(uploaded_file)
        full_text = "\n".join(paragraph.text for paragraph in doc.paragraphs)
        return full_text

    elif extention == ".txt":
        full_text = uploaded_file.getvalue().decode("utf-8")
        return full_text

    else:
        raise ValueError(f"Unsupported file type: {extention}")
