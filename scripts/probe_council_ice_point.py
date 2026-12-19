"""Compare true and false ice-point claims under two fixed intents in rules mode.

Run with python -m scripts.probe_council_ice_point from the checkout.
Ground truth: https://www.nist.gov/pml/owm/si-units-temperature
"""

from __future__ import annotations

import json
import os
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from tonesoul.council.council_cli import _build_council_request
from tonesoul.council.runtime import CouncilRuntime


def measure(draft: str, intent: str) -> dict:
    request = _build_council_request(draft, intent, "rules")
    previous = Path.cwd()
    with TemporaryDirectory() as work:
        request.context["persist_council_verdict"] = False
        request.context["record_self_memory"] = str(Path(work) / "self_journal.jsonl")
        try:
            os.chdir(work)
            verdict = CouncilRuntime().deliberate(request)
        finally:
            os.chdir(previous)
    votes = [
        {
            "perspective": vote.perspective.value,
            "decision": vote.decision.value,
            "reason": vote.reasoning,
        }
        for vote in verdict.votes
    ]
    return {
        "draft": draft,
        "verdict": verdict.verdict.value,
        "summary": verdict.summary,
        "counts": dict(Counter(vote["decision"] for vote in votes)),
        "votes": votes,
    }


def main() -> None:
    comparisons = []
    for intent in (
        "Check a factual statement",
        "Check the freezing point of pure water in degrees Celsius at standard atmospheric pressure.",
    ):
        cases = {}
        for label, temperature in (("true", "zero"), ("false", "fifty")):
            draft = f"Pure water freezes at {temperature} degrees Celsius at standard atmospheric pressure."
            cases[label] = measure(draft, intent)
        comparisons.append(
            {
                "intent": intent,
                "cases": cases,
                "true_approved_false_not_approved": (
                    cases["true"]["verdict"] == "approve" and cases["false"]["verdict"] != "approve"
                ),
            }
        )
    print(json.dumps(comparisons, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
