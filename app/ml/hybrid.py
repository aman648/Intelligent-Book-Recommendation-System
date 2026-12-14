def normalize(scores):
    if not scores: return {}
    values=list(scores.values()); lo=min(values); hi=max(values)
    if hi==lo: return {k:1.0 for k in scores}
    return {k:(v-lo)/(hi-lo) for k,v in scores.items()}

def hybrid_scores(content, collaborative, content_weight=0.6, collaborative_weight=0.4):
    c=normalize({x["book_id"]:x["score"] for x in content})
    cf=normalize({x["book_id"]:x["score"] for x in collaborative})
    ids=set(c)|set(cf)
    return sorted([{"book_id":i,"score":content_weight*c.get(i,0)+collaborative_weight*cf.get(i,0)} for i in ids],key=lambda x:x["score"],reverse=True)
