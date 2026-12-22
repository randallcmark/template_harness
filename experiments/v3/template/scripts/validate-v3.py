"""Structural validation only; not a substitute for project checks."""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "AGENTS.md",
    "docs/agent-v3/project.md",
    "docs/agent-v3/workflow.md",
    "docs/agent-v3/delegation.md",
    "docs/agent-v3/task-template.md",
)
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adopted", action="store_true",
                        help="Require project context to be filled")
    args = parser.parse_args()
    errors = []
    for rel in REQUIRED:
        path = ROOT / rel
        if not path.is_file() or not path.read_text().strip():
            errors.append(f"Missing or empty: {rel}")
            continue
        body = path.read_text()
        if args.adopted and "TODO(project)" in body:
            errors.append(f"Unresolved project context: {rel}")
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if "://" in link or link.startswith("#"):
                continue
            if not (path.parent / link.split("#")[0]).exists():
                errors.append(f"Broken relative link in {rel}: {link}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("V3 structure validated" + (" (adopted context present)" if args.adopted else " (template mode)"))
    return 0

if __name__ == "__main__":
    sys.exit(main())
