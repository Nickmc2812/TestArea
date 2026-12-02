# Severity Matrix

Severity is computed from signals, not opinion. Points are additive.

| Signal | Points |
|---|---|
| Data loss language ("lost my", "overwrote", "gone", ...) | +5 |
| Crash, freeze, hang, or stuck | +3 |
| Customer is on the Enterprise plan | +2 |
| Customer is on the Business plan | +1 |
| Team or user is blocked | +2 |
| Reported as a regression ("after update", ...) | +1 |
| Corroborated by 3+ signals | +2 |
| Corroborated by 2 signals | +1 |

## Mapping

| Score | Severity | Target response | Target fix |
|---|---|---|---|
| 8+ | **P0** | 1 hour | Hotfix same day |
| 5-7 | **P1** | 4 hours | Next patch release |
| 3-4 | **P2** | 2 business days | Within the sprint |
| 0-2 | **P3** | Weekly triage | Backlog |

## Worked example

*"App won't launch after update to 1.4.2"* — Enterprise customer, team of 40 blocked, also
reported internally in Slack:

crash (+3) + Enterprise (+2) + blocked (+2) + regression (+1) + two signals (+1) = **9 → P0**
