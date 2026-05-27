# pdf_parser.py — In-memory PDF decryption and text extraction
# No file is ever written to disk

import io
import pypdf


async def extract_pdf_text(file_bytes: bytes, password: str) -> str:
    """
    Decrypts a Safaricom M-Pesa PDF in RAM using the user's National ID /
    Passport / Registration Number, then extracts all text content.

    Returns the raw text string for AI processing.
    Raises ValueError if the password is incorrect.
    """
    stream = io.BytesIO(file_bytes)
    reader = pypdf.PdfReader(stream)

    if reader.is_encrypted:
        result = reader.decrypt(password)
        if result == 0:
            raise ValueError(
                "Incorrect PDF password. "
                "Please use your National ID, Passport, or Registration Number."
            )

    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    # Explicitly release memory
    del stream
    del reader

    return text
