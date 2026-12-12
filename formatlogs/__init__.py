"""Summarize repeated observations without attributing them to the submitted file."""

from collections import Counter


def top_targets(timeline, limit=10):
    counts = Counter((row["kind"], row["target"]) for row in timeline if row["target"])
    return [
        {"kind": key[0], "target": key[1], "count": n}
        for key, n in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:limit]
    ]
