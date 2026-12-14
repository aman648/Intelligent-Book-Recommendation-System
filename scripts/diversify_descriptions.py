import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app import create_app
from app.extensions import db
from app.models import Book
from app.utils.book_descriptions import generate_description

csv_path = ROOT / "datasets" / "books.csv"

with csv_path.open("r", newline="", encoding="utf-8") as source:
    reader = csv.DictReader(source)
    fieldnames = reader.fieldnames
    rows = list(reader)

for index, row in enumerate(rows):
    row["description"] = generate_description(row["title"], row["genre"], index)

with csv_path.open("w", newline="", encoding="utf-8") as destination:
    writer = csv.DictWriter(destination, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

app = create_app()
with app.app_context():
    updated = 0
    for index, row in enumerate(rows):
        book = Book.query.filter_by(isbn=row["isbn"]).first()
        if book:
            book.description = generate_description(row["title"], row["genre"], index)
            updated += 1
    db.session.commit()

print(f"Updated {updated} database descriptions and diversified datasets/books.csv")
