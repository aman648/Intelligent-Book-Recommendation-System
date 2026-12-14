from flask import Blueprint, request
from sqlalchemy.exc import IntegrityError
from app.extensions import db
from app.models import Rating, User, Book
from app.services.rating_service import user_ratings
from app.utils.responses import success, failure
from app.utils.validators import validate_rating
bp=Blueprint("ratings",__name__)

@bp.post("")
def create_rating():
    data=request.get_json(silent=True) or {}
    try:
        user_id=int(data["user_id"]); book_id=int(data["book_id"]); value=validate_rating(data)
    except (KeyError,TypeError,ValueError) as e: return failure(str(e) or "user_id and book_id are required")
    if not db.session.get(User,user_id): return failure("User not found",404,"not_found")
    if not db.session.get(Book,book_id): return failure("Book not found",404,"not_found")
    rating=Rating(user_id=user_id,book_id=book_id,rating=value); db.session.add(rating)
    try: db.session.commit()
    except IntegrityError: db.session.rollback(); return failure("User has already rated this book",409,"duplicate_rating")
    return success(rating.to_dict(),"Rating created",201)

@bp.get("/user/<int:user_id>")
def get_user_ratings(user_id):
    if not db.session.get(User,user_id): return failure("User not found",404,"not_found")
    return success([r.to_dict() for r in user_ratings(user_id)])

@bp.put("/<int:rating_id>")
def update_rating(rating_id):
    rating=db.session.get(Rating,rating_id)
    if not rating: return failure("Rating not found",404,"not_found")
    try: rating.rating=validate_rating(request.get_json(silent=True) or {})
    except ValueError as e: return failure(str(e))
    db.session.commit(); return success(rating.to_dict(),"Rating updated")

@bp.delete("/<int:rating_id>")
def delete_rating(rating_id):
    rating=db.session.get(Rating,rating_id)
    if not rating: return failure("Rating not found",404,"not_found")
    db.session.delete(rating); db.session.commit()
    return success({"id":rating_id},"Rating deleted")
