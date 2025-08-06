import re

def clean_text(text: str) -> str:
    """
    Remove extra whitespace/newlines and unwanted characters.
    """
    text = re.sub(r"\s+", " ", text)  # squish whitespace
    text = text.strip()
    return text


def chunk_text(text: str, chunk_size: int = 400):
    """
    Splits the cleaned text roughly into chunks of `chunk_size` words.
    """
    text = clean_text(text)
    words = text.split(" ")
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)

    return chunks
