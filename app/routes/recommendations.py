from flask import Blueprint, current_app
import joblib
from app.extensions import db
from app.models import Book, Rating, User
from app.ml.content_based import ContentRecommender
from app.ml.collaborative import CollaborativeRecommender
from app.ml.hybrid import hybrid_scores
from app.utils.responses import success, failure
bp=Blueprint("recommendations",__name__)

def models():
    from pathlib import Path
    p=Path(current_app.config["ARTIFACT_DIR"])
    c=p/"content_recommender.joblib"; cf=p/"collaborative_recommender.joblib"
    if c.exists() and cf.exists(): return joblib.load(c),joblib.load(cf)
    return ContentRecommender().fit(Book.query.all()),CollaborativeRecommender().fit(Rating.query.all())

def books_for(results):
    ids=[x["book_id"] for x in results]
    rows={b.id:b for b in Book.query.filter(Book.id.in_(ids)).all()} if ids else {}
    return [{"book":rows[x["book_id"]].to_dict(),"score":round(x["score"],6)} for x in results if x["book_id"] in rows]

@bp.get("/similar/<int:book_id>")
def similar(book_id):
    if not db.session.get(Book,book_id): return failure("Book not found",404,"not_found")
    c,_=models(); return success(books_for(c.recommend(book_id,10)))

@bp.get("/user/<int:user_id>")
def personalized(user_id):
    if not db.session.get(User,user_id): return failure("User not found",404,"not_found")
    _,cf=models(); result=cf.recommend(user_id,10)
    if not result: return popular_data(10)
    return success(books_for(result))

def popular_data(k=10):
    rows=db.session.query(Book,db.func.avg(Rating.rating).label("avg"),db.func.count(Rating.id).label("n")).join(Rating).group_by(Book.id).order_by(db.func.avg(Rating.rating).desc(),db.func.count(Rating.id).desc()).limit(k).all()
    return [{"book":b.to_dict(),"score":round(float(avg)/5,6),"rating_count":n,"average_rating":round(float(avg),2)} for b,avg,n in rows]

@bp.get("/popular")
def popular(): return success(popular_data(10))

@bp.get("/trending")
def trending():
    rows=db.session.query(Book,db.func.count(Rating.id).label("n")).join(Rating).group_by(Book.id).order_by(db.func.count(Rating.id).desc()).limit(10).all()
    return success([{"book":b.to_dict(),"rating_count":n} for b,n in rows])

@bp.get("/hybrid/<int:user_id>")
def hybrid(user_id):
    if not db.session.get(User,user_id): return failure("User not found",404,"not_found")
    c,cf=models()
    rated={r.book_id for r in Rating.query.filter_by(user_id=user_id).all()}
    # Build content candidates from the user's positively rated books.
    liked=Rating.query.filter_by(user_id=user_id).filter(Rating.rating>=4).all()
    content_results={}
    for r in liked:
        for item in c.recommend(r.book_id,20):
            if item["book_id"] not in rated: content_results[item["book_id"]]=max(content_results.get(item["book_id"],0),item["score"])
    content=[{"book_id":k,"score":v} for k,v in content_results.items()]
    collaborative=cf.recommend(user_id,30)
    return success(books_for([x for x in hybrid_scores(content,collaborative) if x["book_id"] not in rated][:10]))
