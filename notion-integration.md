# Notion Integration

GitHub issues sync into a Notion **Bugs** database so product, support, and engineering work
from one view without needing GitHub access.

## Property mapping

| GitHub | Notion property | Type |
|---|---|---|
| Issue title | Name | Title |
| Issue URL | GitHub link | URL |
| `severity:*` label | Severity | Select (P0-P3) |
| `component:*` label | Component | Select |
| `source:*` label | Source | Select |
| Assignee | Owner | Person |
| State | Status | Status |
| Created at | Reported | Date |

## Suggested views

- **Triage queue** — `Status = Needs triage`, sorted by Severity, then number of signals.
- **P0/P1 board** — board grouped by Status, filtered to P0 and P1.
- **By component** — table grouped by Component, for owning teams.
- **Support view** — filtered to issues with a Zendesk source, so support can track fixes.

## Demo flow

1. Show the raw inputs: Zendesk tickets and Slack messages in different formats.
2. Run `python -m triage_intake` and show 16 signals collapse into 8 issues.
3. Show the GitHub issues with consistent labels and the triage snapshot table.
4. Show the same issues in the Notion Bugs database, then the triage queue view.
5. Ask Notion AI: *"Which P0 and P1 bugs affect enterprise customers?"*
