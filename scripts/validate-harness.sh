#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail() {
  printf 'harness validation failed: %s\n' "$1" >&2
  exit 1
}

required_files=(
  "AGENTS.md"
  "README.md"
  "docs/agent/index.md"
  "docs/agent/task-protocol.md"
  "docs/agent/validation.md"
  "docs/agent/doc-maintenance.md"
  "docs/architecture/index.md"
  "docs/architecture/boundaries.md"
  "docs/product/product-brief.md"
  "docs/product/user-journeys.md"
  "docs/exec-plans/template.md"
  "docs/quality/technical-debt.md"
  "docs/quality/quality-score.md"
)

for path in "${required_files[@]}"; do
  [[ -s "$path" ]] || fail "missing or empty required file: $path"
done

if grep -R "docs/agents/" AGENTS.md docs README.md >/dev/null 2>&1; then
  fail "found stale docs/agents route; use docs/agent"
fi

if find docs -type f -name '*.md' -empty | grep -q .; then
  fail "empty markdown files remain under docs"
fi

if grep -R "TODO(project)" docs README.md >/dev/null 2>&1; then
  printf 'harness validation warning: TODO(project) markers remain; replace them during project adoption\n' >&2
fi

printf 'harness validation passed\n'
