# Engineering Portfolio

A fraud investigator can review only so many alerts in a shift. A shopper can carry only so many orders at once. The tables below link those constraints to the actual queues, assignments and held-out measurements used in each experiment.

## Recommendation & Fulfillment Systems

The shared question is how a prediction becomes a useful product decision: which items to rank, which requests the model can cover, and which orders a feasible plan can serve.

| System | My approach and recorded result | Engineering focus |
| --- | --- | --- |
| [Temporal Recommendations](https://github.com/VEDANT1602/temporal-recommendations) | I trained a PyTorch BPR ranker, split interactions by time, and compared the full eligible MovieLens catalog with popularity. On the same 51 test users, NDCG@10 was **0.1636 versus 0.1377**. The paired interval includes zero; the coverage audit led to an explicit cold-start fallback. | Recommendation training, temporal evaluation, ranking metrics and a release decision that accounts for uncertainty and coverage. |
| [Grocery Batch Planner](https://github.com/VEDANT1602/grocery-batch-planner) | I connected XGBoost duration estimates to OR-Tools CP-SAT, then independently verified assignments and a fallback. Across **600 fictional orders**, buffered optimization served **284 on time versus 275** for buffered greedy. Removing the buffer served 302 on time but made 13 late. | Fulfillment modeling, constraints, verification and an explicit volume/lateness tradeoff. |

[Retail Demand Backtest](https://github.com/VEDANT1602/retail-demand-backtest) extends the planning workflow to store/SKU forecasting. I tested past-only features in a frozen backtest: synthetic WAPE was **0.2239 versus 0.3999** for seasonal naive on 4,800 test rows. The measured outcome is forecast error; inventory or replenishment savings would need a separate operational evaluation.

## Fraud & Claims Review

The shared question is what earns a place in a limited review workflow. I compare additional model complexity and selected thresholds with controls, keeping weak outcomes and unsupported labels in view.

| System | My approach and recorded result | Engineering focus |
| --- | --- | --- |
| [Hybrid Fraud GNN](https://github.com/VEDANT1602/hybrid-fraud-gnn) | I froze prior graph context and trained an inductive PyTorch encoder with CPU XGBoost controls on disjoint synthetic cohorts. At the same **80 reviews**, engineered graph statistics found **19 positives**, while the trained hybrid found **10**. I retained the stronger simple control. | Graph learning, leakage controls, fair model comparison and review-capacity evaluation. |
| [Claims Multilabel Signals](https://github.com/VEDANT1602/claims-multilabel-signals) | I fitted four logistic heads on fictional operational signals, selected thresholds on validation families, and withheld the rare label from the action comparison. On **800 held-out records**, macro F1 for the three supported labels was **0.6075 versus 0.5830** with fixed thresholds. One label regressed, and a declared shifted slice had lower AP. | Multilabel learning, support gates, family-disjoint evaluation and diagnostic reporting. |

## Inference & Training Systems

The shared question is whether a result can survive inspection and recovery. I separate measured hardware arithmetic from integration guides, and saved weights from a complete resumable training state.

| System | My approach and recorded result | Engineering focus |
| --- | --- | --- |
| [Inference Systems Lab](https://github.com/VEDANT1602/inference-systems-lab) | I built streaming contracts, quality gates, fallback accounting and KV-cache checks. A separate free **Tesla T4 float16** run measured **25.626 ms** full recomputation versus **20.790 ms** KV reuse for tiny attention, with maximum difference **6.10e-05**. | Inference contracts, NVIDIA CUDA arithmetic and reproducible teaching material. The small untrained layer is not an LLM serving benchmark; vLLM serving, Nebius and Nsight measurements remain unexecuted. |
| [Checkpoint Integrity Lab](https://github.com/VEDANT1602/checkpoint-integrity-lab) | I captured model, Adam and CPU RNG state, rejected corrupt or incomplete newer snapshots, and resumed a small PyTorch network. Full-state recovery matched continuous training exactly in the recorded same-environment run; weights-only restoration diverged by **0.405736** in maximum parameter difference. | CPU training-state integrity, checkpoint selection and recovery parity. It does not establish GPU, distributed, Ray/FSDP or power-loss recovery. |

## Earlier Projects

My [July 2021 catalog notebook](https://github.com/VEDANT1602/DataScienceProject/blob/a52fa4d2b60274a6d975cbbd10b75d89a8ebc8cf/Netflix_Project-8.ipynb) is the earliest example linked here. The [earlier-work directory](repository-directory.md#earlier-projects-visible-separately-on-my-account) lists the five projects recovered from my previous account, including [FormVision](https://github.com/VEDANT1602/FormVision) and the [knowledge-base prototype](https://github.com/VEDANT1602/LLM-Powered-Knowledge-Base).

Divyesh Rathod, Meet Shah and I co-authored the [ASU car-price report](https://github.com/VEDANT1602/Sales-Prediction-of-Cars-using-ML). The [archive manifest](../legacy/migration-manifest.json) records the source commits and file hashes.

The [portfolio home](../README.md) lists the source data for each featured experiment. The [experience map](linkedin-evidence-map.md) links the projects to related roles, and the [repository directory](repository-directory.md) indexes the older implementations.
