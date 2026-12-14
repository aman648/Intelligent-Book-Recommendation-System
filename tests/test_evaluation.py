from app.ml.evaluation import precision_recall_f1_at_k,ndcg_at_k,rating_metrics
def test_metrics():
    m=precision_recall_f1_at_k([1,2,3],[2,3],3)
    assert m["precision_at_k"]==2/3 and m["recall_at_k"]==1
    assert 0 < ndcg_at_k([2,1],{1:1,2:3},2) <= 1
    assert rating_metrics([3,4],[3,5])["mae"]==0.5
