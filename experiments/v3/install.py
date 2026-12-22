"""Install the experimental v3 template into an existing trial directory."""
import pathlib
import shutil
import sys

SOURCE = pathlib.Path(__file__).resolve().parent / "template"

def install(target):
    target = pathlib.Path(target).absolute()
    if not target.is_dir() or target.is_symlink() or target.resolve() != target:
        raise ValueError("Use an existing directory with no symlink or .. components")
    files = sorted(p for p in SOURCE.rglob("*") if p.is_file())
    pairs = [(p, target / p.relative_to(SOURCE)) for p in files]
    for _, dest in pairs:
        if dest.exists() or dest.is_symlink():
            raise ValueError(f"Destination already exists: {dest}")
        for parent in dest.parents:
            if parent == target:
                break
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise ValueError(f"Unsafe destination parent: {parent}")
    for src, dest in pairs:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with src.open("rb") as inp, dest.open("xb") as out:
            shutil.copyfileobj(inp, out)
    print(f"Installed {len(pairs)} files; fill project context before adoption.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 install.py EXISTING_TRIAL_DIRECTORY")
    try:
        install(sys.argv[1])
    except (ValueError, OSError) as exc:
        sys.exit(f"Installation stopped: {exc}")
