from app.models import Rating
def user_ratings(user_id):
    return Rating.query.filter_by(user_id=user_id).order_by(Rating.created_at.desc()).all()
