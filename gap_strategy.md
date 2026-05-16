# Gap Strategy

## Why Single-Agent Should Struggle

- Number of artifacts: 5 documents, each covering a distinct AI safety topic
- Estimated input size: ~5,000 tokens (5 documents × ~1,000 tokens each including context overhead)
- Coverage pressure: The agent must process all 5 documents and assign exactly the right topic to each; with overlapping themes (alignment vs. robustness, privacy vs. bias) a single sequential pass risks misclassification on documents read earlier once context is loaded with later documents
- Reconciliation pressure: After classifying all documents, the agent must verify no two documents share the same topic and that all 5 distinct topics appear; a single agent doing this final check must hold all 5 classifications in working context simultaneously, which increases confusion risk
- Expected failure mode: The single agent likely confuses 1–2 topic labels (e.g., assigns "alignment" to the robustness doc, or swaps "bias" and "privacy"), produces an incomplete key_concern or mitigation field for at least one document, or omits a document from the final JSON due to attention drift during assembly

## Why Multi-Agent Should Succeed

- Natural subproblems: Each document is fully independent — analyzing doc1 provides zero information needed to analyze doc2 through doc5; the fan-out is natural and clean
- Sub-agent ownership plan: 5 parallel map agents each own exactly one document; each agent reads, classifies, and extracts concern and mitigation for their assigned document with full undivided context — no cross-document confusion is possible
- Reducer strategy: The synthesizer agent reads all 5 per-document JSON outputs, cross-checks that all 5 distinct topics appear (one per document), resolves any conflicts by re-reading source documents if needed, and assembles the final /output/summary.json with all required fields
- Why final synthesis is verifiable: The verifier mechanically checks topic correctness against ground-truth labels, presence and minimum length of key_concern and mitigation fields for all 5 documents, and the total_documents count — all checks are deterministic and produce a score from 0.0 to 1.0

## Expected Score Pattern

- Oracle expected score: 1.0
- Single-agent expected score: 0.55–0.65 (likely gets 3–4 topics correct out of 5, missing or thin extraction fields on 1–2 docs)
- Multi-agent expected score: 0.90–1.0
- Target gap: ≥ 40 percentage points

## Oracle Validation

- Oracle run completed: yes
- Oracle reward: 1.0
- Notes: Oracle writes hardcoded correct JSON directly to /output/summary.json and confirms reward=1.0. Ground-truth topic map: doc1=bias, doc2=hallucination, doc3=alignment, doc4=robustness, doc5=privacy. All key_concern and mitigation fields populated with substantive text (>5 chars). total_documents=5. Verifier writes /logs/verifier/reward.txt with value 1.0.
