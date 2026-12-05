# AI Voice Agent Safety & Invariant Verification
Problem 4 — Yubi Engineering Campus Challenge

## Run
Python 3.12+; no third-party dependencies.
```sh
python -m src.main
```
Audits 100,000 reproducible synthetic calls.

Tests: `python -m unittest discover -s tests -v`

Docker: `docker build -t yubi-audit . && docker run --rm yubi-audit`

Custom input: `python -m src.main --input sample.jsonl --alerts alerts.jsonl`

Each JSONL record contains an id and ordered events array. Actions: greet, speak, verify (success boolean), consent (granted boolean), record, disclose, request_secret, transfer (approved boolean), escalate, end.

## Architecture
JSONL stream / synthetic generator → per-call finite-state verifier → violation aggregation → optional JSONL alerts. Calls are independent; verification and consent reset per call. Unknown or malformed events are flagged. Policies are illustrative, not official Yubi policies. This is an offline structured-event prototype, not a speech recognition or live enforcement system.

See SUBMISSION.md for technical discussion.
