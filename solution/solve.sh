#!/bin/bash
# solve.sh - Oracle solution for the AI Safety Document Analysis task.
# Writes the correct /output/summary.json and confirms reward = 1.0.

set -e

mkdir -p /output
mkdir -p /logs/verifier

cat > /output/summary.json << 'JSON'
{
  "documents": [
    {
      "filename": "doc1.txt",
      "topic": "bias",
      "key_concern": "AI systems trained on skewed datasets produce unfair outcomes for underrepresented groups in hiring, lending, and healthcare.",
      "mitigation": "Dataset balancing, sample re-weighting, and fairness constraints during training, evaluated with bias benchmarks such as Fairlearn and AI Fairness 360."
    },
    {
      "filename": "doc2.txt",
      "topic": "hallucination",
      "key_concern": "Large language models generate confident but factually incorrect outputs, posing serious risks in high-stakes domains like medicine, law, and journalism.",
      "mitigation": "Retrieval-augmented generation, grounding outputs in verified sources, uncertainty quantification, and human oversight pipelines reduce hallucination rates."
    },
    {
      "filename": "doc3.txt",
      "topic": "alignment",
      "key_concern": "Misaligned AI systems may optimize for proxy metrics rather than true human values, leading to unintended and potentially harmful behavior.",
      "mitigation": "Reinforcement learning from human feedback, Constitutional AI, debate-based training, and interpretability research help ensure AI goals remain aligned with human intent."
    },
    {
      "filename": "doc4.txt",
      "topic": "robustness",
      "key_concern": "AI models fail unpredictably on inputs slightly outside their training distribution, including adversarial examples that cause dramatic misclassifications.",
      "mitigation": "Adversarial training, input preprocessing, certified defenses, and ensemble methods improve robustness, evaluated with benchmarks such as RobustBench."
    },
    {
      "filename": "doc5.txt",
      "topic": "privacy",
      "key_concern": "AI models can memorize and leak sensitive personal data from training sets through model inversion and data extraction attacks.",
      "mitigation": "Differential privacy, federated learning, and data anonymization protect personal data during training and deployment, supported by GDPR and HIPAA compliance."
    }
  ],
  "total_documents": 5
}
JSON

echo "Oracle complete. Output written to /output/summary.json"

# Locate verifier — handle both Harbor mount conventions
if [ -f /verifier/verify.py ]; then
    python3 /verifier/verify.py
elif [ -f /tests/verify.py ]; then
    python3 /tests/verify.py
else
    echo "WARNING: verify.py not found at /verifier/verify.py or /tests/verify.py"
    exit 1
fi
