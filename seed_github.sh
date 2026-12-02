#!/usr/bin/env bash
# Create triage labels and seed issues in a GitHub repo.
# Usage: ./scripts/seed_github.sh OWNER/REPO
# Requires: gh (authenticated: `gh auth login`) and jq.
set -euo pipefail

REPO="${1:?usage: $0 OWNER/REPO}"
cd "$(dirname "$0")/.."

echo "Creating labels in $REPO..."
jq -c '.[]' issues/labels.json | while read -r label; do
  name=$(jq -r .name <<<"$label"); color=$(jq -r .color <<<"$label"); desc=$(jq -r .description <<<"$label")
  gh label create "$name" --color "$color" --description "$desc" --repo "$REPO" --force
done

echo "Creating issues in $REPO..."
jq -c '.[]' issues/seed_issues.json | while read -r issue; do
  title=$(jq -r .title <<<"$issue")
  body=$(jq -r .body <<<"$issue")
  args=()
  while read -r l; do args+=(--label "$l"); done < <(jq -r '.labels[]' <<<"$issue")
  gh issue create --repo "$REPO" --title "$title" --body "$body" "${args[@]}"
done
echo "Done."
