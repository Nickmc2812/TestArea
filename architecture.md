# Architecture

## Components

| Module | Responsibility |
|---|---|
| `normalizers.py` | Converts a Zendesk ticket or Slack message into a `BugReport`. Detects component, platform, version, and data-loss language. |
| `dedupe.py` | Clusters reports that share a component and have similar wording (Jaccard similarity on stemmed tokens). The earliest report becomes the primary; the rest attach as duplicates. |
| `severity.py` | Additive scoring rubric that maps to P0-P3. |
| `github_payload.py` | Renders a clustered report as a GitHub issue with labels and a triage snapshot. |
| `cli.py` | Wires the pipeline together. |

## Data model

`BugReport` is the single schema every source maps into:

| Field | Zendesk source | Slack source |
|---|---|---|
| title | ticket subject | first sentence of message |
| reporter | requester | Slack user |
| customer_tier | `plan` custom field | `internal` |
| platform | `os` custom field, else text match | text match |
| app_version | `app_version` custom field, else regex | regex |
| component | keyword match on subject + description | keyword match on text |

## Design decisions

- **Transparent scoring over ML.** Support leads can read the rubric and argue with it. That
  is a feature during rollout: it makes disagreement about severity explicit and fixable.
- **Dedupe preserves every source link.** A merged issue still lists each Zendesk ticket and
  Slack thread, so support can close the loop with each customer.
- **Same-component constraint.** Clustering only merges reports within one component, which
  keeps false merges rare even with a loose similarity threshold.

## Known limitations

Keyword-based component detection is deliberately simple for the demo. A production version
would use an LLM or embeddings for classification and dedupe, and would pull live from the
Zendesk and Slack APIs instead of JSON files.
