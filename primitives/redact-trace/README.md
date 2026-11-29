# RedactTrace

An independent GenLayer primitive for consensus-selected literal redaction plans with deterministic Unicode span expansion and rendering. This is a new contract, not a RangeWitness upgrade. Its source is published under a separate `primitives/redact-trace` directory in the existing builder repository.

**Everything submitted to this contract remains public, including the original text. Never submit real personal information, credentials or secrets.** This is an educational public-text transformation/auditing primitive, not private storage, secure deletion or a guarantee of complete detection.

## Why consensus matters

An application may need several validators to agree on which literal email/phone/token strings in an already-public, authorized fixture should be masked before producing a derived presentation. Detection is subjective. Offsets, repeated occurrences, overlap union, and output hashing should not be. Commit first freezes public input and categories; creator-only resolve independently extracts findings using strict equality of canonical plans. Disagreement fails rather than silently choosing a plan.

Each selected quote must appear verbatim. The contract expands every occurrence, deduplicates and sorts `[start,end)` Unicode code-point ranges, merges overlapping/adjacent ranges, preserves text outside those ranges and inserts `[REDACTED]`. Source and rendered SHA256 digests make output reproducible. A resolved record cannot be mutated.

The model may miss a sensitive string or misclassify public text. Source membership checks do not prove semantic correctness or completeness. Model input is treated as untrusted data. Consensus is not a privacy or security guarantee.

## Run

Python 3: `python tests.py` (20 tests). Unit tests stub the GenLayer runtime to test deterministic business validation; they do not test real independent validators or model accuracy.

For public chain verification, install `genlayer-js@2.0.0-rc.2` and `viem@2.38.5`, then run `node read.mjs` alongside the published deployment.json and scripts/rpc.mjs. No private key is used for reading.

For a fresh builder deployment, use scripts/run.mjs with a private key file supplied locally through GENLAYER_PRIVATE_KEY_FILE; never commit it. `node scripts/run.mjs deploy`, then `node demo.mjs`. The tracker persists transaction hashes before waiting, refuses concurrent sends and pending resubmission, and saves final receipts and net balance costs. Bradbury chain identity and fee limits are checked. A failed network wait must be reconciled using the original transaction, not resent.

The demo uses an `.invalid` email and a clearly synthetic token. It demonstrates repeated quote expansion, three findings, deterministic masking and retention of an unrelated version number. It does not represent real users or adoption. Final chain evidence and costs are recorded separately after finalization.

