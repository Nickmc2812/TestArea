# Contributing

## Setup

No dependencies beyond Python 3.9+.

```bash
python -m unittest discover -s tests
```

## Workflow

1. Pick an issue labeled `good first issue` or one assigned to you.
2. Branch from `main`: `git checkout -b fix/short-description`.
3. Add or update tests for your change.
4. Open a PR using the template; link the issue with `Fixes #123`.

## Changing the severity rubric

Update `triage_intake/severity.py`, `docs/severity-matrix.md`, and the tests together. Explain
which real-world misclassification motivated the change.
