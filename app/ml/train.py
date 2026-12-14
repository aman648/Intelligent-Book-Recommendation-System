from pathlib import Path
import joblib
from sklearn.model_selection import train_test_split
from app.extensions import db
from app.models import Book, Rating
from app.ml.content_based import ContentRecommender
from app.ml.collaborative import CollaborativeRecommender
from app.ml.evaluation import rating_metrics
from app.config import Config

def train_and_save(artifact_dir=None, report_dir=None):
    artifact_dir=Path(artifact_dir or Config.ARTIFACT_DIR); report_dir=Path(report_dir or Config.REPORT_DIR)
    artifact_dir.mkdir(parents=True,exist_ok=True); report_dir.mkdir(parents=True,exist_ok=True)
    books=Book.query.order_by(Book.id).all(); ratings=Rating.query.order_by(Rating.id).all()
    content=ContentRecommender().fit(books); collaborative=CollaborativeRecommender().fit(ratings)
    joblib.dump(content,artifact_dir/"content_recommender.joblib")
    joblib.dump(collaborative,artifact_dir/"collaborative_recommender.joblib")
    # Holdout split is performed by rating rows; model fit uses training rows only for rating prediction baseline.
    if len(ratings)>=5:
        train_rows,test_rows=train_test_split(ratings,test_size=0.2,random_state=42)
        user_means={}
        for r in train_rows: user_means.setdefault(r.user_id,[]).append(r.rating)
        global_mean=sum(r.rating for r in train_rows)/len(train_rows)
        actual=[r.rating for r in test_rows]
        predicted=[sum(user_means.get(r.user_id,[global_mean]))/len(user_means.get(r.user_id,[global_mean])) for r in test_rows]
        rmse_mae=rating_metrics(actual,predicted)
    else: rmse_mae={"rmse":None,"mae":None}
    report={"dataset":{"books":len(books),"ratings":len(ratings)},"split":"random rating-row holdout (80/20, seed=42); held-out rows excluded from baseline fit","rating_prediction":rmse_mae,
            "ranking_metrics":{"precision_at_k":None,"recall_at_k":None,"f1_at_k":None,"ndcg_at_k":None},
            "notes":"Ranking metrics require a defined relevance threshold and per-user held-out ranking protocol; values are null rather than fabricated."}
    import json
    (report_dir/"evaluation_report.json").write_text(json.dumps(report,indent=2))
    return {"books":len(books),"ratings":len(ratings),"artifacts":[str(artifact_dir/"content_recommender.joblib"),str(artifact_dir/"collaborative_recommender.joblib")],"metrics":report}
