# Build your AI engineering portfolio

A set of original project briefs with measurable outcomes. All briefs can start with public, synthetic or user-provided data and free local tooling. Avoid committing private datasets or credentials. These are learning projects, not claims that the implementations already exist in this repository.

| Level | Project | Build | Acceptance check |
|---|---|---|---|
| Beginner | Dataset health inspector | CLI that validates CSV schemas, detects missing and duplicate values, and writes a JSON audit | Correctly identify seeded anomalies across 12 deterministic fixtures |
| Beginner | Model price calculator | Compare explicitly specified token, cache and fixed call prices using a versioned local pricing table | Exact arithmetic for 20 invoice fixtures, including missing price data |
| Beginner | Document search engine | TF-IDF/BM25 search over a small locally owned text corpus | Evaluate precision@5 for at least 20 labeled queries |
| Beginner | Tabular ML baseline | Train 2 simple models with reproducible split and preprocessing inside the pipeline | Report held-out metrics and demonstrate no target leakage |
| Intermediate | RAG evidence assistant | Index a small public-domain corpus, return citations, abstain when evidence is absent | 30 labeled queries: answer correctness, citation validity, abstention |
| Intermediate | Structured extraction pipeline | Extract typed records from synthetic invoices or receipts; reject malformed inputs | Pass schema validation, exact totals and duplicate handling on 40 fixtures |
| Intermediate | Tool-calling agent sandbox | Agent uses a small set of safe mock tools to update a local task board | All 25 scenario tests pass and unauthorized actions are blocked |
| Intermediate | Offline model-serving API | Serve a small model or deterministic baseline via a typed API with health checks | Load test with measured p95 latency and explicit CPU/memory constraints |
| Intermediate | Dataset lineage and rollback | Version source records and derived features as of a prediction timestamp | Correct historical replay through updates, corrections and deletes |
| Advanced | Evaluation harness | Benchmark models using versioned questions, deterministic scoring and a summary report | Repeatable per-case scores, aggregate metrics and subgroup breakdown |
| Advanced | Carbon-aware job scheduler | Schedule hypothetical CPU workloads from real public grid carbon data | No deadline violations; compare total carbon objective with baseline under constraints |
| Advanced | Model release gate | Train a small model, add data checks, version metadata and select release only if tests pass | Simulate regression, confirm release is blocked and rollback succeeds |

## Suggested project documentation

For every project, include a one-paragraph problem statement, architecture diagram or flow, how to run locally, at least one baseline, a test report, a known-failure section, and a cost note. Choose the appropriate repositories from the [learning paths](README.md#contents), not every framework.

## Example capstone plan: evidence assistant

1. **Data:** build 30–50 passages and ground-truth questions from public-domain technical material.
2. **Baseline:** retrieve with simple term matching before using embeddings.
3. **Implementation:** validate retrieved document IDs; answer from citations or return an explicit abstention.
4. **Evaluation:** write objective checks for correct facts, citation IDs, unanswerable questions, and adversarial irrelevant passages.
5. **Delivery:** package the application, provide test input, report runtime on CPU, and record dependencies.

