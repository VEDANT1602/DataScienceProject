# Temporal Recommendations

Only **869 of 8,471** positive test ratings were eligible for the warm-user comparison. On that subset, BPR’s mean NDCG@10 was **0.1636**, against **0.1377** for popularity. Serving a popularity fallback to cold users made 8,291 positives eligible. A rating being eligible for ranking does not tell us where the movie appeared in a top-ten list. [Ranking and coverage results](reports/case-study.md) · [Per-user scores](reports/per_user_test.csv)

![Full-catalog ranking result](reports/ranking.svg)

Popularity and PyTorch matrix factorization use a common chronological split and the full eligible catalog. The [data card](DATA_CARD.md) documents the GroupLens dataset and its terms.

## Run it

Python 3.11, CPU, no API key or GPU required. The committed run used NumPy 1.26.0 and PyTorch 2.9.1+cpu with two CPU threads.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

After reading the [GroupLens research-use terms](https://files.grouplens.org/datasets/movielens/ml-100k-README.txt):

```bash
python run.py --download --benchmark
```

The download is approximately 5 MB. It stays under ignored `data/raw/`; raw ratings are not redistributed. The downloader checks the pinned archive SHA-256, extracts only the expected ratings member, and rejects duplicates/invalid ratings. If a managed Windows Python installation lacks the relevant trusted CA, use the operating system's verified HTTPS stack rather than disabling certificate verification:

```powershell
New-Item -ItemType Directory -Force data/raw | Out-Null
Invoke-WebRequest -Uri https://files.grouplens.org/datasets/movielens/ml-100k.zip -OutFile data/raw/ml-100k.zip
python run.py --download --benchmark
```

No-network smoke run on the original fixture:

```bash
python run.py --benchmark --data data/fixture.tsv --output artifacts/fixture-run
```

`reports/metrics.json`, `reports/per_user_test.csv`, `reports/ranking.svg` and `reports/case-study.md` are generated together. Re-running replaces them with the new run; measured runtime may change with hardware and load. Keep fixture outputs separate from the real-data report.

To regenerate the story and charts from the saved numerical evidence without fitting models again:

```bash
python render_report.py
```

## The experiment contract

| Choice | Implementation |
|---|---|
| Decision | Does BPR warrant further offline validation against popularity? |
| Grain | One user-item rating; duplicates are rejected |
| Split | Global timestamps: first ~70% train, next ~15% validation, final ~15% test; timestamp ties stay together |
| Positive | Rating >=4 |
| Candidate universe | Every item observed in training, minus the user's previous ratings |
| Selection | Validation macro NDCG@10 chooses 16 or 32 factors; seed 42, 16 epochs, learning rate .02 |
| Test | Frozen training model; exclude training and validation history; full eligible catalog, no evaluation negative sampling; warm means at least one positive training rating |
| Measures | Macro Recall@10 and NDCG@10, catalog coverage, positive-target coverage, cold-start exclusions |
| Secondary system audit | Frozen selected model for warm users, popularity fallback for users without positive training signal; explicitly labeled as an audit-driven diagnostic |
| Uncertainty | Paired bootstrap over observed test users, not over training runs or future populations |

## Inspiration and attribution

[Build Your Own X](https://github.com/codecrafters-io/build-your-own-x) inspired the implementation format. The pairwise objective follows [Rendle et al., UAI 2009](https://arxiv.org/abs/1205.2618). GroupLens distributes the underlying ratings under its own [dataset terms](DATA_CARD.md).


[Portfolio sources and dataset terms](../../docs/provenance.md)
