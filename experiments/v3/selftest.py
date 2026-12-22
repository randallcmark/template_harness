"""Exercise the installer and the real command path with disposable fixture data."""
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent

def check(args, success=True):
    result = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)
    if (result.returncode == 0) != success:
        raise AssertionError(result.stdout + result.stderr)
    return result.stdout + result.stderr

def main():
    with tempfile.TemporaryDirectory() as tmp:
        trial = pathlib.Path(tmp) / "trial"
        trial.mkdir()
        check([ROOT / "install.py", trial])
        check([ROOT / "install.py", trial], False)
        validate = trial / "scripts/validate-v3.py"
        runner = trial / "scripts/run-v3.py"
        check([validate])
        check([validate, "--adopted"], False)
        check([runner], False)
        project = trial / "docs/agent-v3/project.md"
        project.write_text(project.read_text().replace("TODO(project)", "disposable fixture"))
        # A tiny runnable CLI with a real user-path assertion.
        (trial / "fixture.py").write_text("import sys\nprint(sys.argv[1].upper())\n")
        (trial / "test_fixture.py").write_text(
            "import subprocess, sys\n"
            "output = subprocess.check_output([sys.executable, 'fixture.py', 'hello'], text=True)\n"
            "assert output == 'HELLO\\n', output\n")
        cfg = {k: {"status": "not_applicable", "reason": "No separate stage in disposable fixture"}
               for k in ("setup", "build", "check", "test", "smoke")}
        cfg["test"] = {"status": "run", "commands": [[sys.executable, "test_fixture.py"]]}
        cfg["smoke"] = {"status": "run", "commands": [[sys.executable, "test_fixture.py"]]}
        config = trial / "validation.json"
        config.write_text(json.dumps(cfg))
        check([validate, "--adopted"])
        assert "smoke: passed" in check([runner])
        (trial / "fixture.py").write_text("print('BROKEN')\n")
        assert "Validation failed" in check([runner, "--stage", "test"], False)
        # No smoke stage may execute after the first failed stage in full mode.
        failure = check([runner], False)
        assert "smoke: executing" not in failure
        print("V3 self-test passed: adoption, collision refusal, incomplete rejection, real CLI test, failure propagation.")
if __name__ == "__main__":
    main()
