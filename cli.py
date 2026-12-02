"""Usage: python -m triage_intake [--data sample-data] [--out issues/seed_issues.json]"""
import argparse
import json
from pathlib import Path

from .dedupe import cluster
from .github_payload import to_issue
from .normalizers import from_slack, from_zendesk
from .severity import assign_severity

SEVERITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}


def run(data_dir: Path) -> list:
    tickets = json.loads((data_dir / "zendesk_tickets.json").read_text())
    messages = json.loads((data_dir / "slack_messages.json").read_text())
    reports = [from_zendesk(t) for t in tickets] + [from_slack(m) for m in messages]
    primaries = cluster(reports)
    for r in primaries:
        r.severity = assign_severity(r)
    primaries.sort(key=lambda r: (SEVERITY_ORDER[r.severity], -r.report_count))
    return primaries


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="sample-data")
    ap.add_argument("--out", default=None, help="write GitHub issue payloads to this file")
    args = ap.parse_args()

    primaries = run(Path(args.data))
    issues = [to_issue(r) for r in primaries]

    total = sum(r.report_count for r in primaries)
    print(f"{total} raw signals -> {len(primaries)} triaged issues\n")
    for r in primaries:
        print(f"{r.severity}  [{r.component:<10}] x{r.report_count}  {r.title}")

    if args.out:
        Path(args.out).write_text(json.dumps(issues, indent=2) + "\n")
        print(f"\nWrote {len(issues)} issue payloads to {args.out}")


if __name__ == "__main__":
    main()
