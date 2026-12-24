"""Determine whether repository changes require container delivery."""

import argparse
import os
import re
import subprocess


DOCUMENTATION_FILES = {
    "README.md",
    "scripts/README.md",
    ".github/workflows/documentation.yml",
}


DOCUMENTATION_DIRECTORIES = (
    "docs/",
    "screenshots/",
    "diagrams/",
    "scripts/documentation/",
)


def is_documentation_only_path(path: str) -> bool:
    """Identify explicitly allowed documentation paths."""

    return (
        path in DOCUMENTATION_FILES
        or path.startswith(DOCUMENTATION_DIRECTORIES)
    )


def requires_delivery(
    event: str,
    changed_paths: list[str] | None = None,
) -> bool:
    """Determine whether application delivery is required."""

    if event == "workflow_dispatch":
        return True

    if event == "pull_request":
        return False

    if event != "push":
        raise ValueError(f"Unsupported event: {event}")

    if not changed_paths:
        return True

    return any(
        not is_documentation_only_path(path)
        for path in changed_paths
    )


def changed_files(
    before: str,
    after: str,
) -> list[str] | None:
    """Inspect all changes introduced by a push."""

    for revision in (before, after):

        if not re.fullmatch(
            r"(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})",
            revision,
        ):
            return None

        if not revision.strip("0"):
            return None

    result = subprocess.run(
        [
            "git",
            "diff",
            "--name-only",
            "--no-renames",
            "-z",
            before,
            after,
            "--",
        ],
        capture_output=True,
        check=False,
    )

    if result.returncode != 0:
        return None

    return [
        os.fsdecode(path)
        for path in result.stdout.split(b"\0")
        if path
    ]


def main() -> int:
    """Expose the delivery decision to GitHub Actions."""

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--event",
        required=True,
        choices=[
            "push",
            "pull_request",
            "workflow_dispatch",
        ],
    )

    parser.add_argument("--before", default="")

    parser.add_argument("--after", default="")

    args = parser.parse_args()

    paths = (
        changed_files(args.before, args.after)
        if args.event == "push"
        else None
    )

    required = requires_delivery(
        args.event,
        paths,
    )

    value = str(required).lower()

    if paths is None and args.event == "push":

        print(
            "Commit change scope unavailable. "
            "Preserving application delivery."
        )

    print(f"Container delivery required: {value}")

    output = os.environ.get("GITHUB_OUTPUT")

    if output:

        with open(
            output,
            "a",
            encoding="utf-8",
        ) as file:

            file.write(
                f"delivery_required={value}\n"
            )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
