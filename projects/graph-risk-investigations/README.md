# Shared devices in a fraud-review queue

Adding seven days of prior customer–device links to the same boosted-tree model found 18 positive outcomes in 126 reviews, up from nine. Eight of those nine extra positives came before the simulated change in fraud behavior. Both queues used the same daily review budget. [Held-out predictions](reports/predictions.csv) · [Results by period](reports/metrics.json)

![Review outcomes at fixed capacity on the synthetic holdout](reports/review-capacity.svg)

The generator includes legitimate users who share devices. For each transaction, the model can see only links created before its timestamp. Customer and device IDs are disjoint across splits. The experiment compares two feature sets on fictional events, with both the estimator and its settings held fixed. [Generator and data card](DATA_CARD.md) · [Investigation cards](reports/investigation-cards.json) · [Case study](reports/case-study.md)

## Run the complete experiment

Python 3.11 is the tested runtime. The CLI defaults OpenMP, OpenBLAS and MKL to one process-local thread before numerical imports, while respecting explicit caller overrides.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m graph_risk demo --out runs/reproduction
```

No API key, external dataset, model download or GPU is needed. To keep a fresh experiment separate from the committed run:

```bash
python -m graph_risk demo --out runs/seed-42 --seed 42
python -m graph_risk report --out runs/seed-42
```

## The framework

```mermaid
flowchart LR
    A[Event and availability contract] --> B[Prior 7-day bipartite graph]
    B --> C[Static and graph feature views]
    C --> D[Same estimator and frozen parameters]
    D --> E[Fixed daily review capacity]
    E --> F[Evidence cards and held-out audit]
```

| Boundary | Implementation |
|---|---|
| Event availability | Features use `[t-7days, t)`; same-time peers are excluded |
| Label availability | Fit and audit cutoffs are separate from event dates |
| Identity leakage | Customer and device IDs are disjoint across train, validation and test; IDs are not model inputs |
| Comparison | Same HGB parameters; the additional graph feature view is the changed mechanism |
| Review capacity | `floor(0.05 * events_per_day)`, deterministic ties by event ID |
| Human oversight | Evidence cards describe observed links; no automatic account action or fraud accusation |
| Reproducibility | Original generator, exact packaged data, source/data hashes, row-level scores and generated narrative |

The existing [Point-in-time Risk](../point-in-time-risk/) project explores replay, checkpoints and late-event handling. This project focuses on graph context and investigation. It assumes in-order event availability and does not claim distributed serving scale or production latency.

## Sources and rights

Primary conceptual references: [time-respecting graph features](https://arxiv.org/abs/2603.06632), [temporal-shift evaluation critique](https://arxiv.org/abs/2604.19514), [HGB API](https://scikit-learn.org/1.3/modules/generated/sklearn.ensemble.HistGradientBoostingClassifier.html) and [average precision](https://scikit-learn.org/1.3/modules/generated/sklearn.metrics.average_precision_score.html).

The original code and synthetic data are covered by the [MIT license](LICENSE). The implementation follows the build-and-explain direction of [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x).
