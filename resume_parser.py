
from pypdf import PdfReader
from docx import Document
from io import BytesIO


def extract_text_from_pdf(file):
    """Extract text from a PDF resume."""

    pdf = PdfReader(file)
    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_docx(file):
    """Extract text from a DOCX resume."""

    document = Document(file)
    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_resume_text(file):
    """Identify file type and extract resume text."""

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        return extract_text_from_pdf(file)

    elif filename.endswith(".docx"):
        return extract_text_from_docx(file)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
