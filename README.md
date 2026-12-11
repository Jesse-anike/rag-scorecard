# RAG SCORECARD — Retrieval Metrics Benchmark

An offline evaluation toolkit for RAG systems using precision@k, recall@k, reciprocal rank, and normalized discounted cumulative gain.

## Features
- Compute precision@k and recall@k from relevance labels.
- Compute reciprocal rank and NDCG.
- Evaluate multiple queries and aggregate metrics.
- Use explicit relevant document IDs for reproducibility.

## Run
```bash
python -m unittest discover -s tests -v
python main.py evaluate samples/retrieval.json
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
