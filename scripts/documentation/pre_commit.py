"""Run documentation synchronisation before Git commits."""

import os
import subprocess
import sys

from pathlib import Path


if __package__ in (None, ""):

    sys.path.insert(
        0,
        str(Path(__file__).resolve().parents[2]),
    )


from scripts.documentation.sync_docs import (
    PROJECT_ROOT,
    apply_changes,
    build_change_plan,
)


def unstaged_paths(root: Path) -> list[str]:
    """Identify changes outside the staged commit."""

    commands = [
        ["git", "diff", "--name-only", "-z", "--"],
        [
            "git",
            "ls-files",
            "--others",
            "--exclude-standard",
            "-z",
        ],
    ]

    paths = set()

    for command in commands:

        result = subprocess.run(
            command,
            cwd=root,
            capture_output=True,
            check=True,
        )

        paths.update(
            os.fsdecode(path)
            for path in result.stdout.split(b"\0")
            if path
        )

    return sorted(paths)


def run_pre_commit(root: Path) -> int:
    """Synchronise documentation and validate a staged change."""

    pending = unstaged_paths(root)

    if pending:

        print(
            "PRE-COMMIT BLOCKED: Unstaged or untracked "
            "repository changes require review."
        )

        for path in pending:
            print(f"REVIEW: {path}")

        print(
            "Stage intended changes or set unrelated changes aside "
            "before attempting the commit again."
        )

        return 1

    changes = build_change_plan(root)

    if changes:

        backup = apply_changes(changes)

        print(
            "Documentation automatically synchronised."
        )

        print(f"Backup location: {backup}")

        for change in changes:
            print(f"UPDATED: {change.filename}")

        print(
            "Commit paused. Review and stage the generated "
            "documentation changes, then retry."
        )

        return 1

    print("Documentation consistency: PASSED")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "scripts/documentation/tests",
            "-p",
            "test_*.py",
            "-v",
        ],
        cwd=root,
    )

    if result.returncode != 0:

        print(
            "PRE-COMMIT BLOCKED: Regression tests failed."
        )

        return result.returncode

    print("PRE-COMMIT DOCUMENTATION VALIDATION: PASSED")

    return 0


def main() -> int:

    try:

        return run_pre_commit(PROJECT_ROOT)

    except Exception as error:

        print(
            f"PRE-COMMIT ERROR: {error}",
            file=sys.stderr,
        )

        return 2


if __name__ == "__main__":
    raise SystemExit(main())
