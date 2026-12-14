from flask import Blueprint, request
from sqlalchemy import or_
from app.extensions import db
from app.models import User
from app.utils.responses import success, failure

bp = Blueprint("users", __name__)


@bp.get("")
def get_users():
    try:
        page = max(1, int(request.args.get("page", 1)))
        per_page = min(100, max(1, int(request.args.get("per_page", 20))))
    except ValueError:
        return failure("page and per_page must be integers")

    query = User.query
    search = request.args.get("q", "", type=str).strip()
    if search:
        pattern = f"%{search}%"
        query = query.filter(or_(User.username.ilike(pattern), User.email.ilike(pattern)))

    pagination = query.order_by(User.id.asc()).paginate(page=page, per_page=per_page, error_out=False)
    return success(
        [user.to_dict() for user in pagination.items],
        meta={"page": page, "per_page": per_page, "total": pagination.total, "pages": pagination.pages},
    )


@bp.get("/<int:user_id>")
def get_user(user_id):
    user = db.session.get(User, user_id)
    return success(user.to_dict()) if user else failure("User not found", 404, "not_found")
