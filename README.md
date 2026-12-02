# Bug Triage Intake

> **Demo repository.** Everything here is fictional sample data created to demonstrate a
> Notion workflow. No real customer, ticket, or employee data is included.

## The problem

For a fast-moving AI code editor, bug reports arrive from many places:

- **Zendesk** — customer support tickets
- **Slack** — internal reports from support, sales engineering, and dogfooding channels

The problem is not volume. It is **inconsistent triage**: the same bug is reported three times
in three formats, severity is a judgment call that varies by person, and engineers lose time
figuring out what is real before they can start fixing anything.

## The approach

Standardize intake so every signal, regardless of source, ends up in the same shape:

```mermaid
flowchart LR
    Z[Zendesk tickets] --> N[Normalize]
    S[Slack messages] --> N
    N --> D[Deduplicate across sources]
    D --> V[Score severity P0-P3]
    V --> G[GitHub issue]
    G --> NO[Notion bug database]
    NO --> E[Engineering: triage to code]
```

1. **Capture** signals from Zendesk and Slack (see [`sample-data/`](sample-data)).
2. **Normalize** them into one schema: component, platform, version, customer tier, data-loss risk.
3. **Deduplicate** near-identical reports across sources and keep every source link.
4. **Score** severity with a transparent additive rubric ([docs/severity-matrix.md](docs/severity-matrix.md)).
5. **File** a GitHub issue with consistent labels and a triage snapshot table.
6. **Sync** into Notion, where product, support, and engineering share one view ([docs/notion-integration.md](docs/notion-integration.md)).

## Quickstart

Requires Python 3.9+ and no third-party packages.

```bash
python -m triage_intake                              # print the triaged queue
python -m triage_intake --out issues/seed_issues.json  # also write GitHub issue payloads
python -m unittest discover -s tests                 # run the tests
```

Example output:

```
16 raw signals -> 8 triaged issues

P0  [agent     ] x2  Agent edits applied to wrong package in monorepo
P0  [startup   ] x2  App won't launch after update to 1.4.2
P1  [completion] x3  Editor freezes when accepting tab completion in large file
P1  [chat      ] x2  Chat lost my whole conversation after laptop woke from sleep
...
```

To create the labels and issues in a GitHub repo (requires the [`gh` CLI](https://cli.github.com) and `jq`):

```bash
./scripts/seed_github.sh Nickmc2812/TestArea
```

## Repository layout

| Path | Purpose |
|---|---|
| `triage_intake/` | Normalizers, dedupe, severity scoring, GitHub payload builder |
| `sample-data/` | Fictional Zendesk tickets and Slack messages |
| `issues/seed_issues.json` | Generated GitHub issue payloads |
| `docs/` | Architecture, triage process, severity matrix, Notion integration |
| `.github/` | Issue and PR templates |
| `scripts/seed_github.sh` | Creates labels and issues via `gh` |
| `tests/` | Unit tests |
