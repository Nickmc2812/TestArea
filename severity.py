"""Transparent, additive severity scoring. See docs/severity-matrix.md."""
from .models import BugReport

CRASH_WORDS = ["crash", "won't launch", "wont launch", "freez", "hang", "stuck"]
REGRESSION_WORDS = ["regression", "since update", "after update", "after the update", "since 1."]

BLOCKER_WORDS = ["blocked", "entire team", "can't work", "cannot work"]

TIER_POINTS = {"enterprise": 2, "business": 1}


def score(report: BugReport) -> int:
    text = f"{report.title} {report.description}".lower()
    points = 0
    if report.data_loss:
        points += 5
    if any(w in text for w in CRASH_WORDS):
        points += 3
    if any(w in text for w in BLOCKER_WORDS):
        points += 2
    if any(w in text for w in REGRESSION_WORDS):
        points += 1
    points += TIER_POINTS.get(report.customer_tier, 0)
    # Corroboration: the same bug reported in several places is a stronger signal.
    if report.report_count >= 3:
        points += 2
    elif report.report_count == 2:
        points += 1
    return points


def assign_severity(report: BugReport) -> str:
    s = score(report)
    if s >= 8:
        return "P0"
    if s >= 5:
        return "P1"
    if s >= 3:
        return "P2"
    return "P3"
