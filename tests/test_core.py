import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import metrics,evaluate
class RAGScorecardTests(unittest.TestCase):
 def test_perfect_retrieval(self): self.assertEqual(metrics(["a","b"],["a","b"],2)["recall_at_k"],1)
 def test_first_rank(self): self.assertEqual(metrics(["x","a"],["a"],2)["reciprocal_rank"],.5)
 def test_aggregate(self): self.assertEqual(evaluate([{"retrieved":["a"],"relevant":["a"]}],1)["aggregate"]["ndcg_at_k"],1)
