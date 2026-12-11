from __future__ import annotations
import argparse,json,math
from pathlib import Path
def metrics(retrieved, relevant, k=None):
 k=k or len(retrieved); top=retrieved[:k]; rel=set(relevant); hits=[1 if x in rel else 0 for x in top]
 precision=sum(hits)/k if k else 0; recall=sum(hits)/len(rel) if rel else 0
 rr=next((1/(i+1) for i,x in enumerate(top) if x in rel),0)
 dcg=sum(v/math.log2(i+2) for i,v in enumerate(hits)); ideal=sum(1/math.log2(i+2) for i in range(min(len(rel),k))); ndcg=dcg/ideal if ideal else 0
 return {"precision_at_k":round(precision,4),"recall_at_k":round(recall,4),"reciprocal_rank":round(rr,4),"ndcg_at_k":round(ndcg,4)}
def evaluate(rows,k=5):
 scores=[metrics(x["retrieved"],x["relevant"],k) for x in rows]
 keys=scores[0].keys() if scores else []
 return {"query_count":len(scores),"k":k,"aggregate":{key:round(sum(s[key] for s in scores)/len(scores),4) for key in keys} if scores else {},"per_query":scores}
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); e=s.add_parser("evaluate"); e.add_argument("file"); e.add_argument("-k",type=int,default=5); a=p.parse_args(); print(json.dumps(evaluate(json.loads(Path(a.file).read_text()),a.k),indent=2))
if __name__=="__main__":main()
