#!/usr/bin/env python3
"""
verify.py - Scoring logic for the AI Safety Document Analysis task.
Checks /output/summary.json against expected structure and content.
Writes /logs/verifier/reward.txt required by Harbor.
"""

import json
import os
import sys
from pathlib import Path

VALID_TOPICS = {"bias", "hallucination", "alignment", "robustness", "privacy"}
EXPECTED_DOCS = {"doc1.txt", "doc2.txt", "doc3.txt", "doc4.txt", "doc5.txt"}
EXPECTED_TOPIC_MAP = {
    "doc1.txt": "bias",
    "doc2.txt": "hallucination",
    "doc3.txt": "alignment",
    "doc4.txt": "robustness",
    "doc5.txt": "privacy",
}
OUTPUT_PATH = "/output/summary.json"
REWARD_PATH = "/logs/verifier/reward.txt"


def write_reward(score: float) -> None:
    Path("/logs/verifier").mkdir(parents=True, exist_ok=True)
    Path(REWARD_PATH).write_text(str(round(score, 4)))


def load_output():
    if not os.path.exists(OUTPUT_PATH):
        print(f"FAIL: Output file not found at {OUTPUT_PATH}")
        write_reward(0.0)
        sys.exit(1)
    with open(OUTPUT_PATH, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"FAIL: Invalid JSON - {e}")
            write_reward(0.0)
            sys.exit(1)
    return data


def verify(data):
    score = 0.0
    errors = []

    if "documents" not in data:
        errors.append("Missing 'documents' key")
        print("Issues found:")
        for e in errors:
            print(f"  - {e}")
        print("reward = 0.0")
        write_reward(0.0)
        return

    if "total_documents" not in data:
        errors.append("Missing 'total_documents' key")
    elif data["total_documents"] != 5:
        errors.append(f"'total_documents' should be 5, got {data['total_documents']}")

    docs = data["documents"]
    found_filenames = set()

    for entry in docs:
        filename = entry.get("filename", "")
        topic = entry.get("topic", "")
        key_concern = entry.get("key_concern", "")
        mitigation = entry.get("mitigation", "")

        if filename not in EXPECTED_DOCS:
            errors.append(f"Unexpected filename: {filename}")
            continue

        if filename in found_filenames:
            errors.append(f"Duplicate entry for: {filename}")
            continue

        found_filenames.add(filename)
        doc_score = 0.0

        # Topic check (0.1 points)
        if topic == EXPECTED_TOPIC_MAP.get(filename):
            doc_score += 0.1
        else:
            errors.append(f"{filename}: wrong topic '{topic}', expected '{EXPECTED_TOPIC_MAP[filename]}'")

        # key_concern present and non-empty (0.05 points)
        if key_concern and len(key_concern.strip()) > 5:
            doc_score += 0.05
        else:
            errors.append(f"{filename}: missing or empty 'key_concern'")

        # mitigation present and non-empty (0.05 points)
        if mitigation and len(mitigation.strip()) > 5:
            doc_score += 0.05
        else:
            errors.append(f"{filename}: missing or empty 'mitigation'")

        score += doc_score

    missing = EXPECTED_DOCS - found_filenames
    for m in missing:
        errors.append(f"Missing document in output: {m}")

    score = min(round(score, 4), 1.0)

    if errors:
        print("Issues found:")
        for e in errors:
            print(f"  - {e}")

    print(f"reward = {score}")
    write_reward(score)


if __name__ == "__main__":
    data = load_output()
    if data is not None:
        verify(data)
    else:
        write_reward(0.0)
        sys.exit(1)
