# Problem 4 – AI Voice Agent Safety & Invariant Verification
Candidate Name: Pavithra R
Institution & Roll Identifier: College of Engineering Guindy | 2022239015
GitHub Repository Link: https://github.com/Pavimeenakshi/yubi-challenge
Target Commit Hash: Submit final SHA separately; a commit cannot contain its own hash.

## 1. Problem Definition
Audit autonomous voice-agent interactions at 100,000 calls per day for policy breaches. The prototype assumes trusted, ordered structured action logs, with illustrative policies covering identity verification, recording consent, secret requests and transfers.

## 2. Solution Approach with Use Case
Ingest complete call records from JSONL or generate synthetic calls. Track verification, consent and termination state independently for each call. Evaluate every action against its preconditions and collect violations. Aggregate counts and optionally export alerts for review. Disclosure following failed verification is flagged. Deterministic rules provide explainable decisions without model inference costs.

## 3. User Interface Design
A command-line interface accepts input files and optional alert output paths. JSON summaries support integration with dashboards.

## 4. System Architecture & Technical Approach
A finite-state verifier processes ordered events. State consists of three Boolean variables. Disclosure requires successful verification; recording requires active consent; transfer requires verification and explicit approval. Secret requests are prohibited. Runtime is O(E) for E events; memory is O(V) for findings in the current call, plus aggregate counters and the current input record. JSONL ingestion avoids loading the entire dataset.

## 5. Invariants, Concurrency & Edge Conditions
Every call starts unverified and without consent. Revocation takes effect immediately. Only actual JSON Boolean true grants verification, consent or approval. Actions after termination and unknown or malformed events are flagged. Ten unit tests cover safe and unsafe actions, revocation, malformed input and misleading Boolean strings. Calls can be partitioned across workers without shared mutable policy state; parallel execution is not implemented.

## 6. Empirical Benchmarks & Performance Metrics
A local prototype run on Linux x86_64, AMD EPYC 9V74, Python 3.13.5 audited 100,000 synthetic calls in 0.247 seconds (404,810 calls/second). It flagged all 10,049 deliberately injected failed-verification disclosures with no false positives on the remaining synthetic calls. All ten unit tests passed locally. Seed 42; six events per synthetic call. Measurements include generation and verification but exclude external I/O and speech processing. Synthetic accuracy is not evidence of real-world detection accuracy. Docker build and remote execution were not tested.

## 7. Trade-Off Analysis & Scalability Limits
Rules are fast and interpretable but cannot identify nuanced violations hidden in free-form speech or forged logs. At 10x scale, input parsing, durable alert writes and upstream transcription may dominate. Proposed improvements: partitioned queues keyed by call ID, authenticated event producers, versioned policies, bounded records, human review and independent transcript classification. Production requires real labeled data, load tests and policy validation.

## 8. AI Assistance Audit Log
OpenAI ChatGPT (GPT-6.2) generated the prototype, tests and documentation. A potential flawed approach is treating verification values by truthiness: the string "false" would incorrectly grant access. The implementation uses strict Boolean identity checks and a regression test. This is a design hazard identified during AI-assisted construction, not a claim that a prior faulty implementation was executed. Candidate review and live defense remain necessary.
