from flask import Blueprint, request
from sqlalchemy.exc import IntegrityError
from app.extensions import db
from app.models import Book
from app.services.book_service import list_books
from app.utils.responses import success, failure
from app.utils.validators import validate_book
bp = Blueprint("books", __name__)

@bp.get("")
def get_books():
    try:
        page=max(1, int(request.args.get("page",1))); per_page=min(100,max(1,int(request.args.get("per_page",20))))
    except ValueError: return failure("page and per_page must be integers")
    pagination=list_books(page,per_page,request.args.get("genre"),request.args.get("q"))
    return success([b.to_dict() for b in pagination.items], meta={"page":page,"per_page":per_page,"total":pagination.total,"pages":pagination.pages})

@bp.get("/<int:book_id>")
def get_book(book_id):
    book=db.session.get(Book,book_id)
    return success(book.to_dict()) if book else failure("Book not found",404,"not_found")

@bp.post("")
def create_book():
    data=request.get_json(silent=True) or {}
    try: book=Book(**validate_book(data))
    except ValueError as e: return failure(str(e))
    db.session.add(book)
    try: db.session.commit()
    except IntegrityError: db.session.rollback(); return failure("ISBN must be unique",409,"conflict")
    return success(book.to_dict(),"Book created",201)

@bp.put("/<int:book_id>")
def update_book(book_id):
    book=db.session.get(Book,book_id)
    if not book: return failure("Book not found",404,"not_found")
    try: changes=validate_book(request.get_json(silent=True) or {},partial=True)
    except ValueError as e: return failure(str(e))
    for key,value in changes.items(): setattr(book,key,value)
    try: db.session.commit()
    except IntegrityError: db.session.rollback(); return failure("ISBN must be unique",409,"conflict")
    return success(book.to_dict(),"Book updated")

@bp.delete("/<int:book_id>")
def delete_book(book_id):
    book=db.session.get(Book,book_id)
    if not book: return failure("Book not found",404,"not_found")
    db.session.delete(book); db.session.commit()
    return success({"id":book_id},"Book deleted")
