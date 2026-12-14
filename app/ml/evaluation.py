import math
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

def precision_recall_f1_at_k(recommended, relevant, k=10):
    rec=set(recommended[:k]); rel=set(relevant)
    precision=len(rec&rel)/k if k else 0.0
    recall=len(rec&rel)/len(rel) if rel else 0.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    return {"precision_at_k":precision,"recall_at_k":recall,"f1_at_k":f1}
def ndcg_at_k(recommended, relevance, k=10):
    dcg=sum((2**relevance.get(item,0)-1)/math.log2(i+2) for i,item in enumerate(recommended[:k]))
    ideal=sorted(relevance.values(),reverse=True)[:k]
    idcg=sum((2**v-1)/math.log2(i+2) for i,v in enumerate(ideal))
    return dcg/idcg if idcg else 0.0
def rating_metrics(actual,predicted):
    if not actual: return {"rmse":None,"mae":None}
    return {"rmse":float(mean_squared_error(actual,predicted)**0.5),"mae":float(mean_absolute_error(actual,predicted))}
