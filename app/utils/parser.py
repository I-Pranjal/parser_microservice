import io
import pdfplumber
from docx import Document

def extract_text(filename: str, file_bytes: bytes) -> str:
    """
    Detects file type from filename, extracts & returns raw text.
    """
    name = filename.lower()
    if name.endswith(".txt"):
        return file_bytes.decode("utf-8", errors="ignore")

    elif name.endswith(".pdf"):
        text = ""
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

    elif name.endswith(".docx"):
        text = ""
        doc = Document(io.BytesIO(file_bytes))
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text

    else:
        raise ValueError("Unsupported file type")
