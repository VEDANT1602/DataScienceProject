# Approving one account change

A retry and a second approval must not turn one requested plan change into two updates. In 40 fictional evaluation cases, the workflow produced six changes and six matching audit events. It rejected 29 requests as expected. [Case-level outcomes](results/cases.jsonl) · [Measured totals](results/metrics.json)

The example changes account plans and support-case status in tenant-scoped SQLite databases. A reviewer signs the exact proposed change. At execution time the service checks the request, actor, expiry and record version before writing a receipt. A deterministic router chooses tools, so the measurements describe the transaction protocol. [Trust boundary](docs/architecture.md)

## From signed approval to execution receipt

```text
Trusted application identity boundary
  Principal(tenant, actor, roles)       [no model-supplied identity]
               |
       fixed tool registry
        /       |        \
 read-only SQL  KPI     request change
        |       |        |
 physical tenant DB     pending request + exact review preview
                         |
                  distinct reviewer
                         |
                 HMAC approval claims
                         |
              execute + re-check claims/version
                         |
            BEGIN IMMEDIATE transaction
           mutation + receipt + audit COMMIT
```

- **Narrow changes:** `set_plan` and `set_case_status`, with explicit payload schemas and allowed values.
- **One detached payload:** request and execution boundaries take a canonical JSON snapshot before validation. Digests, retry fingerprints, stored requests and mutations all use that snapshot, including while waiting for a database lock.
- **Transaction-bound review:** the approval includes the requester, reviewer, tenant, operation, payload digest, expected version, expiry, and request ID. A reviewer acknowledges the preview's digest.
- **At most one mutation:** duplicate executions return an idempotent receipt. Concurrent calls serialize around the database transaction. A changed request or stale version fails.
- **Bounded reads:** a read-only SQLite connection, table/function authorizer, instruction budget, SQL/column/expression limits, and output row limit. Tenant data lives in separate database files.
- **Registered computation:** four named KPI queries with explicit denominators. There is no arbitrary Python execution surface.
- **Honest evaluation:** 40 original evaluation contracts and eight separate development examples. Each case checks the return outcome, final mutation count, and execution audit count.

## Run it

Python **3.11 or newer**. No packages, API keys, downloads, cloud accounts, model servers, or paid calls are required.

```powershell
python -m approval_workflow demo
python -m unittest discover -s tests -v
python -m approval_workflow benchmark --output runs/my-check
```

Run these from this project directory. The demo and suite create temporary fictional tenant databases and remove them afterward. Signing keys are generated in memory; approval tokens are not written to result files. `--output` may point to another directory; report links are computed for that location.

The current suite contains 84 tests, including the 48 fixture cases. Two regression tests hold a real writer lock, mutate the caller's dictionary after preflight, and verify that the original request/approved action survives unchanged. The execution test would otherwise apply an unapproved plan value; the request test would persist a different payload from its retry fingerprint.

## Read the evidence

- [Generated case study and measured results](results/case-study.md)
- [Per-case JSONL, including expected and actual outcomes](results/cases.jsonl)
- [Machine-readable metrics and source/fixture hashes](results/metrics.json)
- [Architecture, trust boundary, and known limits](docs/architecture.md)
- [Customer discovery and staged rollout workshop template](docs/rollout-workshop.md)
- [Original fixture and data card](data/DATA_CARD.md)
- [Reusable workshop configuration template](config/workshop-template.json)

The 40 public evaluation cases and eight development cases specify expected mutations, rejections and receipts. For an implementation review, compare those expectations with the recorded rows, then use the [workshop template](docs/rollout-workshop.md) to define the operations and acceptance criteria for a particular application.

## Sources and license

Design references include [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP transaction authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html), and the [Python 3.11 SQLite API](https://docs.python.org/3.11/library/sqlite3.html).

Code, synthetic fixtures, and original reports are available under the [MIT license](LICENSE).
