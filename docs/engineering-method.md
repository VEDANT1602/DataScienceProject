# How the comparison changes the decision

In the MovieLens experiment, 8,471 positive ratings fell in the test period. The factor model could score only 869 of them under the original eligibility rules. A fallback raised that number to 8,291. That tells me how many cases the system can serve. To judge ranking, I compare the two models on the same 51 warm users instead. [Ranking protocol and measured results](../projects/temporal-recommendations/)

For the fraud queue, I hold the daily review capacity fixed and move the feature window back to just before each transaction. Adding prior device links to the same fitted model family found 18 positive outcomes in 126 synthetic reviews. The baseline found nine. In the shifted part of the simulation, the advantage narrowed to one. [Graph construction and holdout evidence](../projects/graph-risk-investigations/)

Sometimes the question is what to count as a legitimate action. A repeated approval request can return a successful response even if it writes the same change twice. The workflow lab checks the database mutation and the audit receipt as well as the response. [Transaction contracts and per-case records](../projects/approval-workflow-lab/)

Those decisions set the scope of the claims. The retrieval cases are fictional, the recommendation data are observed ratings, and the GPU timing covers one attention layer on one T4. Each sample links to its data and the command that reproduces its numbers. [Data sources and preparation](provenance.md)
