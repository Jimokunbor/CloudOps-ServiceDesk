"""Install the documentation pre-commit hook safely."""

import os
import subprocess

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def main() -> int:

    configuration = subprocess.run(
        [
            "git",
            "config",
            "--get",
            "core.hooksPath",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )

    if configuration.returncode == 0:

        print(
            "A custom Git hooks directory is configured. "
            "Review it before installation."
        )

        return 1

    if configuration.returncode != 1:

        print("Unable to validate Git hooks configuration.")

        return 1

    result = subprocess.run(
        [
            "git",
            "rev-parse",
            "--path-format=absolute",
            "--git-path",
            "hooks/pre-commit",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )

    destination = Path(
        result.stdout.strip()
    )

    source = (
        ROOT
        / "scripts/documentation/hooks/pre-commit"
    )

    content = source.read_text(
        encoding="utf-8-sig"
    ).encode("utf-8")

    if not content.startswith(b"#!/bin/sh\n"):

        raise RuntimeError(
            "Invalid pre-commit hook template."
        )

    if destination.exists():

        if destination.read_bytes() == content:

            print(
                "Documentation pre-commit hook is already installed."
            )

            return 0

        print(
            "An existing pre-commit hook was detected. "
            "It will not be overwritten."
        )

        return 1

    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with destination.open("xb") as file:

        file.write(content)

    os.chmod(
        destination,
        0o755,
    )

    print("Hook installed:", destination)

    print(
        "DOCUMENTATION PRE-COMMIT HOOK INSTALLATION: PASSED"
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
