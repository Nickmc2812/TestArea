"""Cluster near-duplicate reports (same component, similar wording) across sources."""
import re
from typing import List

from .models import BugReport

STOPWORDS = {
    "the", "a", "an", "is", "in", "on", "of", "to", "and", "for", "my", "it", "i",
    "after", "when", "with", "again", "was", "are", "that", "this", "me", "we",
    "has", "have", "had", "at", "or", "so", "but", "not", "be", "from", "than",
}


def tokens(report: BugReport) -> set:
    text = f"{report.title} {report.description}".lower()
    # Crude stemming (first 5 chars) so "freezes" / "freezing" / "freeze" match.
    return {w[:5] for w in re.findall(r"[a-z0-9]+", text) if w not in STOPWORDS and len(w) > 2}


def similarity(a: BugReport, b: BugReport) -> float:
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def cluster(reports: List[BugReport], threshold: float = 0.12) -> List[BugReport]:
    """Return one primary report per cluster; the rest are attached as .duplicates.

    The earliest report in each cluster becomes the primary.
    """
    ordered = sorted(reports, key=lambda r: r.created_at)
    primaries: List[BugReport] = []
    for report in ordered:
        match = next(
            (
                p for p in primaries
                if p.component == report.component
                and report.component != "unknown"
                and similarity(p, report) >= threshold
            ),
            None,
        )
        if match:
            match.duplicates.append(report)
        else:
            primaries.append(report)
    return primaries
