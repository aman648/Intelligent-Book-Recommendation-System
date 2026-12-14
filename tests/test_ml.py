def test_algorithms_and_training(app,sample,tmp_path):
    from app.models import Book,Rating
    from app.ml.content_based import ContentRecommender
    from app.ml.collaborative import CollaborativeRecommender
    from app.ml.hybrid import hybrid_scores
    from app.ml.train import train_and_save
    with app.app_context():
        c=ContentRecommender().fit(Book.query.all())
        assert c.recommend(sample["book"],5)
        cf=CollaborativeRecommender().fit(Rating.query.all())
        assert isinstance(cf.recommend(sample["user"],5),list)
        assert hybrid_scores([{"book_id":1,"score":.8}],[{"book_id":2,"score":.7}])
        result=train_and_save(tmp_path/"artifacts",tmp_path/"reports")
        assert len(result["artifacts"])==2
        assert (tmp_path/"artifacts"/"content_recommender.joblib").exists()
        assert (tmp_path/"reports"/"evaluation_report.json").exists()
