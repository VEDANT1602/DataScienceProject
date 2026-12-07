# Original work, references and dataset terms

Vedant Thaker supplied the problem framing and decision-analysis examples. AI tools assisted with implementation. The experiments below measure the public work samples. The [experience map](linkedin-evidence-map.md) identifies the historical work each sample illustrates.

## Conceptual starting points

[Build Your Own X](https://github.com/codecrafters-io/build-your-own-x) is a curated index of tutorials, rather than a single project or dataset. Its AI model, neural network, search engine, database and distributed systems categories motivated the selection of problems here.

Evidence Gate relates to the index's [RAG from Scratch](https://github.com/langchain-ai/rag-from-scratch) reference. Risk explores the availability and replay questions behind a database-backed ML workflow. Recommendations explores the index's neural-network and search/ranking themes.

Each project links its reported figures to its own measured outputs.

## Data boundaries

- **Evidence Gate:** original fictional documents and evaluation cases. No employer or customer records.
- **Point-in-time Risk:** deterministic synthetic transactions. The generator defines the task; results cannot establish real fraud effectiveness.
- **Temporal Recommendations:** MovieLens obtained from [GroupLens](https://grouplens.org/datasets/movielens/100k/). The raw dataset is excluded from this repository. Follow the project's data card and official terms before downloading or using it.
- **Graph Risk Investigations:** original synthetic events and opaque entity identifiers, with strict prior-context features and disjoint split entities. Synthetic fraud labels are experiment ground truth, not allegations about real people.
- **Approval Workflow Lab:** fictional SaaS tenants and authored protocol cases. The deterministic planner is not a tested LLM, and trusted principals simulate an upstream authentication boundary.
- **Inference Systems Lab:** original local streaming fixtures, five fictional contracts and tiny seeded PyTorch tensors. Actual local CPU measurements remain separate from the subsequent free Colab Tesla T4 CUDA arithmetic run. vLLM serving, Nebius and Nsight paths remain unexecuted. Optional Colab/model use follows the linked provider/model terms.

The earlier Netflix exercise used an eleven-column local catalog CSV. The [revised notebook](../Netflix_Project-8.ipynb) includes aggregate output and an input checksum. Anyone with a licensed local copy can recalculate the queries with `python scripts/netflix_catalog.py path/to/catalog.csv` from the repository root. The original source rows stay outside the repository.

New project code is covered by the [MIT license](../LICENSE). Third-party data retains its own terms. The historical notebook retains its original rights.

## New standalone fulfillment and agent experiments

The [repository directory](repository-directory.md) links Grocery Batch Planner, Fulfillment Policy Lab, Agent Replay Lab and Decision Memory Lab. Each contains original code, original synthetic/authored fixtures, results and its own provenance record. Agent Replay Lab and Decision Memory Lab credit the concepts inspected in [ECC](https://github.com/affaan-m/ECC) at `b38be6a7f6350964d59328b52f0624e1d1d552d1`; ECC installers and runtime were not executed. Fulfillment methods use primary technical references and the role's engineering themes, not copied company implementations or historical resume figures.

## November 9 standalone collection

The [22-project directory](new-projects-2026-11-09.md) distinguishes the published repositories from the locally prepared studies. The [source map](project-source-map.json) records each topic reference and its commit. Each public project supplies its own fixtures, measured outputs, license and assistance disclosure.

## Historical repositories

The [legacy collection](../legacy/README.md) is an exact tracked-file migration from Vedant160297, which Vedant identified as his other account. Its source commits, authors, dates, co-author credits and file hashes are retained. The migration does not turn an older prototype or report into a newly validated production system. Original archived files keep their existing rights; only the new index, manifest and verification script fall under this portfolio's MIT scope.
