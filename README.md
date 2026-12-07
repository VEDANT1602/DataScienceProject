# Vedant Thaker · Machine learning engineering

After losing access to a repository tied to my Ace Infoway email, I brought the work I could recover and my newer public ML experiments together here.

| Project | Where the evidence comes from | What I found |
| --- | --- | --- |
| [Fulfillment policy evaluation](https://github.com/VEDANT1602/fulfillment-policy-lab) | ZOZO's public recommendation logs and randomized traffic | I estimated 5.175 clicks per 1,000 impressions. The randomized arm recorded 5.111 after weighting the days to the same traffic mix. One day's estimate missed by more than two clicks per 1,000. |
| [Dispatch ETA](https://github.com/VEDANT1602/dispatch-eta-lab) | 51,698 NYC green taxi trips in August 2024 | XGBoost beat a pickup-zone and time median by 1.33 seconds in mean absolute error. The median's upper bound covered 66 more trips. |
| [Movie recommendations](https://github.com/VEDANT1602/temporal-recommendations) | GroupLens MovieLens 100K ratings | The warm-user comparison covered 869 of 8,471 positive test ratings. Adding a popularity fallback made 8,291 eligible for scoring. |
| [Fraud review queues](https://github.com/VEDANT1602/hybrid-fraud-gnn) | Public European card transactions for the hourly queue, synthetic device links for the graph study | With five reviews per hour on the second day, XGBoost caught 80 frauds and logistic regression caught 67. Each used 120 slots. |
| [Inference systems](https://github.com/VEDANT1602/inference-systems-lab) | Seven timing trials on one NVIDIA T4 | For one attention layer, median time fell from 25.626 ms with full recomputation to 20.790 ms with KV reuse. End-to-end serving is still unmeasured. |
| [Training recovery](https://github.com/VEDANT1602/checkpoint-integrity-lab) | A CPU PyTorch run with two deliberately unusable saves | The loader recovered at step 12. Restoring Adam and random state along with the weights reproduced the uninterrupted run through step 40. |

My [July 2021 Netflix catalog notebook](https://github.com/VEDANT1602/DataScienceProject/blob/a52fa4d2b60274a6d975cbbd10b75d89a8ebc8cf/Netflix_Project-8.ipynb) is still available at its first commit. The [five restored personal projects](legacy/) retain their source history and credits. The [collection notes](docs/collection-notes.md) cover the November 19 revisions and how to run the older experiments.

For my studies of attention timing, classifier evaluation and learning from delayed cues, see the [research library](https://github.com/VEDANT1602/research-library).
