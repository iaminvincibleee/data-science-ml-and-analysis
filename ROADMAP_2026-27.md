# One-Year AI & Data Science Portfolio Roadmap

**Window:** 11 Dec 2026–10 Dec 2027 (365 days)  
**Cadence:** one planned work session every other day (about 183 sessions). The schedules in the three new application repositories run real tests on alternating days; they do not create commits, PRs, or repositories. Create a commit or PR only when a reviewed project change is ready.

> **Disclosure:** This roadmap and the starter portfolio are AI-assisted. Any generated code, analysis, data, and results must be reviewed, tested, and clearly labeled. Synthetic data is not evidence about real populations or markets.

## Working rhythm

For each two-day slot: (1) implement one small, testable increment; (2) add or update a test, explain the result and limitations, then commit a coherent change or open a reviewable PR. If a day is missed, continue with the next item—do not backfill empty commits. Keep credentials, personal data, and unlicensed datasets out of the repositories.

## 52 weekly deliverables

| Week | Focus and tangible outcome |
|---:|---|
| 1 | Reproduce the baseline churn API; document features, synthetic-data generation, and baseline metrics. |
| 2 | Add a confusion matrix and precision/recall analysis with a fixed test split. |
| 3 | Add probability calibration and a threshold comparison; document costs of false positives/negatives. |
| 4 | Add a baseline model comparison and explain the selection criteria. |
| 5 | Add input schema/versioning and edge-case validation to the Flask API. |
| 6 | Add model artifact metadata: data-generation seed, package versions, and metric snapshot. |
| 7 | Add structured logging and request IDs without logging raw feature values. |
| 8 | Add API error contract examples and test malformed JSON, missing fields, and non-finite numbers. |
| 9 | Profile the house-price regressor; compare Ridge with a simple baseline. |
| 10 | Add residual plots and segment-level error analysis on synthetic data. |
| 11 | Document leakage-safe preprocessing and deterministic experiment reproduction. |
| 12 | Add a prediction batch endpoint with size limits and tests. |
| 13 | Add API pagination or filtering for the finance dashboard's mock holdings. |
| 14 | Improve React loading, empty, and error states; add accessible labels. |
| 15 | Add frontend component tests for portfolio totals and allocations. |
| 16 | Add currency formatting tests and clarify that all displayed amounts are fictional. |
| 17 | Add an export-to-CSV feature for mock data and test escaping. |
| 18 | Add responsive chart/visualization for allocation with a text alternative. |
| 19 | Create a small, licensed tabular EDA notebook with data provenance and caveats. |
| 20 | Add missingness and outlier analysis with reproducible figures. |
| 21 | Compare two public datasets or synthetic generators and explain comparability limits. |
| 22 | Build a time-series forecasting baseline; use chronological validation and a naive comparator. |
| 23 | Add forecast error metrics and prediction interval caveats. |
| 24 | Create a YOLO inference walkthrough with a small, licensed sample image and expected output. |
| 25 | Add object-detection evaluation notes: precision, recall, mAP, and failure examples. |
| 26 | Add a dataset card for a permitted object-detection dataset; document license and splits. |
| 27 | Add an image preprocessing/augmentation ablation with fixed seeds. |
| 28 | Build prompt examples for structured extraction with schema validation and negative cases. |
| 29 | Add a prompt version comparison harness with a fixed synthetic evaluation set. |
| 30 | Add prompt injection resistance examples and document the limits of string-based checks. |
| 31 | Add a hallucination/abstention evaluation set with source-grounded expected answers. |
| 32 | Add Ragas evaluation instructions and record metric/model versions for a reproducible run. |
| 33 | Add DeepEval checks with documented thresholds and example failures. |
| 34 | Add Promptfoo test cases for refusal, groundedness, and prompt regression. |
| 35 | Add a Presidio anonymization walkthrough using synthetic PII only. |
| 36 | Add a data governance note: retention, redaction, licensing, and safe logging. |
| 37 | Improve baseline RAG retrieval: compare chunk sizes on a fixed query set. |
| 38 | Add retrieval metrics such as recall@k and a small hand-reviewed relevance set. |
| 39 | Add citations and an explicit insufficient-evidence response test to RAG. |
| 40 | Compare lexical retrieval with a small embedding-based alternative and report trade-offs. |
| 41 | Add a bounded query rewrite step to agentic RAG and test its retrieval budget. |
| 42 | Add an agent workflow trace with tool inputs/outputs redacted and deterministic fixtures. |
| 43 | Compare single-agent, multi-agent, and deterministic workflow on task success and latency. |
| 44 | Add safety boundaries for tools: input validation, read-only defaults, timeout, and handoff cap. |
| 45 | Add a regression evaluation set spanning finance, RAG, and classification demos. |
| 46 | Add a model card/template describing intended use, out-of-scope use, and limitations. |
| 47 | Add software supply-chain checks: dependency review and minimal container images. |
| 48 | Add CI coverage for test, lint, and frontend production build across the portfolio. |
| 49 | Add a local Docker Compose walkthrough and troubleshoot clean-install reproducibility. |
| 50 | Review accessibility, API docs, and README quick starts across projects. |
| 51 | Re-run the project evaluations, compare to baselines, and publish honest results and failures. |
| 52 | Portfolio review: archive weak demos, prioritize the strongest projects, and publish a concise index. |

## Completion standard

A portfolio item is complete when its source, setup steps, tests or reproducible evaluation, data/model provenance, and limitations are documented. Do not claim production readiness, benchmark wins, or real-world impact without supporting evidence. The alternating-day CI schedules are finite and stop after the stated 365-day window; review the action run history periodically and disable them if no longer useful.
