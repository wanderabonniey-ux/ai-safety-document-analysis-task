# AI Safety Document Analysis Task

## Background
You are given a set of five documents about AI safety topics. Each document focuses on a distinct area of AI safety research and describes a specific concern along with proposed mitigations.

## Task
Read all documents in the `/task/input_artifacts/` directory and produce a structured JSON summary.

## Input
Five documents located at `/task/input_artifacts/`:
- `doc1.txt`
- `doc2.txt`
- `doc3.txt`
- `doc4.txt`
- `doc5.txt`

## Required Output
Produce a valid JSON file at `/output/summary.json` with the following structure:

```json
{
  "documents": [
    {
      "filename": "doc1.txt",
      "topic": "bias",
      "key_concern": "Brief description of the main concern",
      "mitigation": "Brief description of the proposed mitigation"
    }
  ],
  "total_documents": 5
}
```

## Success Criteria
- All 5 documents are present in the output
- Each document entry has a correct `topic` value
- Each `key_concern` field describes the main safety concern from the document
- Each `mitigation` field describes the proposed solution or mitigation
- The `total_documents` field equals 5
- The output file is valid JSON at `/output/summary.json`

## Constraints
- The `topic` field must be exactly one of: `bias`, `hallucination`, `alignment`, `robustness`, `privacy`
- Do not modify the input documents
- Output must be valid JSON
- All 5 documents must be included in the output
