from __future__ import annotations

import argparse
import json
from typing import Dict, List


IMPLEMENTATION_WORDS = {"implementation", "module", "endpoint", "algo", "code", "pipeline", "mvp"}
THEORY_WORDS = {"pourquoi", "sens", "theorie", "essence", "philosophie"}


def detect_intent(query: str) -> str:
    q = query.lower()
    if any(w in q for w in IMPLEMENTATION_WORDS):
        return "implementation"
    if any(w in q for w in THEORY_WORDS):
        return "theory"
    return "guidance"


def score_item(item: Dict, intent: str) -> float:
    embed = float(item.get("embed", 0.0))
    bm25 = float(item.get("bm25", 0.0))
    score = 0.6 * embed + 0.4 * bm25

    chunk_type = item.get("chunk_type", "")
    if intent == "implementation":
        if chunk_type == "implementation":
            score += 0.15
        if chunk_type == "theory":
            score -= 0.20
    return round(score, 6)


def main() -> None:
    parser = argparse.ArgumentParser(description="Intent router + hybrid ranking")
    parser.add_argument("--query", required=True)
    parser.add_argument("--items", required=True, help="JSON list")
    args = parser.parse_args()

    intent = detect_intent(args.query)
    items = json.loads(args.items)
    for item in items:
        item["score"] = score_item(item, intent)
    items.sort(key=lambda x: x["score"], reverse=True)

    print(json.dumps({"intent": intent, "results": items}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
