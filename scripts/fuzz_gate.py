"""Select the existing fuzz matrix and validate its aggregate GitHub job result."""

import os
import subprocess
import sys


WATCH = (
    "src", "fuzz", "Cargo.toml", ".github/workflows/fuzz.yml",
    "scripts/fuzz_gate.py", "scripts/test_fuzz_gate.py",
)


def required(event, base, head, cwd=None):
    if event in ("schedule", "workflow_dispatch"):
        return True
    if event != "pull_request" or not base or not head:
        raise ValueError("missing pull request comparison")
    # Use the complete Git history instead of a truncated changed-files list.
    # Count both ends of renames. With ambiguous merge bases, run the matrix.
    bases = subprocess.check_output(
        ["git", "merge-base", "--all", base, head], cwd=cwd, text=True,
        stderr=subprocess.PIPE,
    ).splitlines()
    if len(bases) != 1:
        return True
    diff = subprocess.run(
        ["git", "diff", "--quiet", "--no-renames", bases[0], head, "--", *WATCH],
        cwd=cwd,
    )
    if diff.returncode not in (0, 1):
        diff.check_returncode()
    return diff.returncode == 1


def passed(scope, needed, matrix):
    return scope == "success" and (needed, matrix) in {
        ("true", "success"),
        ("false", "skipped"),
    }


if __name__ == "__main__":
    if sys.argv[1:] == ["scope"]:
        run = required(os.environ["GITHUB_EVENT_NAME"], os.getenv("BASE"), os.getenv("HEAD_SHA"))
        print("needed=" + str(run).lower())
    elif sys.argv[1:] == ["check"]:
        results = tuple(os.getenv(key) for key in ("SCOPE", "NEEDED", "MATRIX"))
        print("Scope, required, matrix", results)
        if not passed(*results):
            sys.exit("Missing or unsuccessful required fuzz result")
    else:
        sys.exit("Expected scope or check")
