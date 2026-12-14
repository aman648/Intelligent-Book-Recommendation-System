import re
def clean_text(value):
    value = (value or "").lower()
    value = re.sub(r"[^a-z0-9\s]", " ", value)
    return re.sub(r"\s+", " ", value).strip()
def book_document(book):
    return clean_text(" ".join([book.title or "", book.author or "", book.genre or "", book.description or ""]))
