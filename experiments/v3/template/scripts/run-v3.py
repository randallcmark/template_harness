"""Execute the project's explicit validation contract from the checkout root."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = ("setup", "build", "check", "test", "smoke")

def load_contract():
    config = json.loads((ROOT / "validation.json").read_text())
    if not isinstance(config, dict) or set(config) != set(STAGES):
        raise ValueError("validation.json must define exactly: " + ", ".join(STAGES))
    for stage, entry in config.items():
        if not isinstance(entry, dict):
            raise ValueError(f"{stage}: expected an object")
        if entry.get("status") == "run":
            commands = entry.get("commands")
            if not isinstance(commands, list) or not commands or not all(
                isinstance(c, list) and c and all(isinstance(x, str) and x for x in c)
                for c in commands
            ):
                raise ValueError(f"{stage}: configure nonempty argv arrays, no implicit shell")
        elif entry.get("status") == "not_applicable":
            if not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
                raise ValueError(f"{stage}: provide why this is inapplicable or validated elsewhere")
        else:
            raise ValueError(f"{stage}: unconfigured or invalid status; configure all stages before running")
    return config

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=STAGES, help="Run only the selected stage")
    args = parser.parse_args()
    try:
        config = load_contract()
        for stage in ([args.stage] if args.stage else STAGES):
            entry = config[stage]
            if entry["status"] == "not_applicable":
                print(f"{stage}: N/A ({entry['reason']})", flush=True)
                continue
            for argv in entry["commands"]:
                print(f"{stage}: executing configured command", flush=True)
                subprocess.run(argv, cwd=ROOT, check=True)
            print(f"{stage}: passed", flush=True)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1
    print("Selected configured stages passed; N/A stages were not tested.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
