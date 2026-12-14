from app.models import Book
from app.extensions import db
def list_books(page=1, per_page=20, genre=None, q=None):
    query = Book.query
    if genre: query = query.filter(Book.genre.ilike(f"%{genre}%"))
    if q: query = query.filter(db.or_(Book.title.ilike(f"%{q}%"), Book.author.ilike(f"%{q}%")))
    return query.order_by(Book.id).paginate(page=page, per_page=per_page, error_out=False)
