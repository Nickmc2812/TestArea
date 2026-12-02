"""Render a clustered BugReport as a GitHub issue payload."""
from .models import BugReport


def _links(report: BugReport) -> str:
    rows = [report] + report.duplicates
    return "\n".join(
        f"- **{r.source}** [{r.source_id}]({r.source_url}) — {r.reporter} ({r.customer_tier})"
        for r in rows
    )


def to_issue(report: BugReport) -> dict:
    tiers = sorted({r.customer_tier for r in [report] + report.duplicates})
    body = f"""## Summary
{report.description}

## Triage snapshot
| Field | Value |
|---|---|
| Severity | **{report.severity}** |
| Component | `{report.component}` |
| Platform | {report.platform} |
| App version | {report.app_version} |
| Data loss risk | {"Yes" if report.data_loss else "No"} |
| Signals | {report.report_count} |
| Customer tiers | {", ".join(tiers)} |

## Source signals
{_links(report)}

---
_Created by `triage_intake` — sample/demo data, not real customer reports._
"""
    return {
        "title": f"[{report.component}] {report.title}",
        "body": body,
        "labels": [
            f"severity:{report.severity}",
            f"component:{report.component}",
            f"source:{report.source}",
            "needs-triage",
        ],
    }
