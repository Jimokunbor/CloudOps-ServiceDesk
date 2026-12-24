"""Orchestrate CloudOps ServiceDesk documentation synchronisation."""

import argparse
import codecs
import difflib
import os
import re
import stat
import sys
import tempfile

from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit


# Support direct execution from the repository root.
if __package__ in (None, ""):
    sys.path.insert(
        0,
        str(Path(__file__).resolve().parents[2]),
    )


from scripts.documentation.metadata import (
    PROJECT_ROOT,
    MetadataError,
    load_metadata,
    resolve_project_path,
)

from scripts.documentation.inventory import (
    InventoryError,
    build_inventory,
    is_allowed_path,
)

from scripts.documentation.validators import (
    ValidationError,
    find_insertion_point,
    validate_all,
)

from scripts.documentation.generators import (
    GenerationError,
    MarkdownGenerator,
)


from scripts.documentation.reconciliation import (
    ReconciliationError,
    reconcile_document,
)


class SynchronisationError(RuntimeError):
    """Raised when controlled documentation synchronisation fails."""


@dataclass(frozen=True)
class DocumentChange:
    """Represent an individual proposed documentation change."""

    filename: str
    path: Path
    original_bytes: bytes
    updated_bytes: bytes
    original_text: str
    updated_text: str


def decode_document(raw: bytes) -> tuple[str, str, bytes]:
    """Decode a document while identifying its original encoding."""

    encodings = (
        (codecs.BOM_UTF32_LE, "utf-32-le"),
        (codecs.BOM_UTF32_BE, "utf-32-be"),
        (codecs.BOM_UTF16_LE, "utf-16-le"),
        (codecs.BOM_UTF16_BE, "utf-16-be"),
        (codecs.BOM_UTF8, "utf-8"),
    )

    for marker, encoding in encodings:

        if raw.startswith(marker):

            return (
                raw[len(marker):].decode(encoding),
                encoding,
                marker,
            )

    return raw.decode("utf-8"), "utf-8", b""


def generated_boundaries(
    strategy: str,
) -> tuple[str, str]:
    """Return controlled generated section boundaries."""

    identifier = (
        "evidence-register"
        if strategy == "append_evidence"
        else "documentation-sync"
    )

    return (
        f"<!-- BEGIN GENERATED: {identifier} -->",
        f"<!-- END GENERATED: {identifier} -->",
    )


def marker_matches(content: str, marker: str) -> list:
    """Locate exact marker lines without consuming line endings."""

    pattern = re.compile(
        rf"^{re.escape(marker)}(?=\r?$)",
        re.MULTILINE,
    )

    return list(pattern.finditer(content))


def render_managed_block(
    generator: MarkdownGenerator,
    target: dict,
    strategy: str,
) -> str:
    """Generate content within controlled Markdown boundaries."""

    begin, end = generated_boundaries(strategy)

    sections = [
        generator.render_section(section, target)
        for section in target["sections"]
    ]

    body = "\n\n".join(sections)

    if (
        "<!-- BEGIN GENERATED:" in body
        or "<!-- END GENERATED:" in body
    ):
        raise SynchronisationError(
            "Generated content contains reserved boundary markers."
        )

    if strategy == "managed_block":

        body = (
            "## Automatically maintained technical information\n\n"
            "This section is generated from the project metadata "
            "and repository source inventory.\n\n"
            + body
        )

    return f"{begin}\n\n{body}\n\n{end}"


def update_managed_block(
    content: str,
    block: str,
    placement,
    strategy: str,
) -> str:
    """Insert or replace a managed block without rewriting authorship."""

    begin, end = generated_boundaries(strategy)

    starts = marker_matches(content, begin)
    ends = marker_matches(content, end)

    newline = (
        "\r\n"
        if "\r\n" in content
        else "\n"
    )

    block = block.replace("\n", newline)

    if not starts and not ends:

        index = find_insertion_point(
            content,
            placement,
        )

        before = content[:index]
        after = content[index:]

        if before and not before.endswith(newline * 2):

            before += (
                newline
                if before.endswith(newline)
                else newline * 2
            )

        return (
            before
            + block
            + (newline * 2 if after else newline)
            + after
        )

    if len(starts) != 1 or len(ends) != 1:

        raise SynchronisationError(
            "Missing or duplicate generated section boundaries."
        )

    start = starts[0].start()
    finish = ends[0].end()

    if finish <= start:

        raise SynchronisationError(
            "Generated section boundaries are incorrectly ordered."
        )

    return (
        content[:start]
        + block
        + content[finish:]
    )


def validate_generated_links(
    root: Path,
    document: Path,
    generated: str,
) -> None:
    """Validate local Markdown links in newly generated content."""

    pattern = re.compile(
        r"!?\[[^\]\n]*\]\(([^)\n]+)\)"
    )

    for match in pattern.finditer(generated):

        destination = urlsplit(match.group(1))

        if destination.scheme in {"http", "https"}:
            continue

        if destination.scheme or destination.netloc:

            raise SynchronisationError(
                "Unsupported generated link scheme."
            )

        if not destination.path:
            continue

        relative = unquote(destination.path)

        if Path(relative).is_absolute():

            raise SynchronisationError(
                "Absolute generated link is not permitted."
            )

        target = (
            document.parent / relative
        ).resolve()

        if not target.is_relative_to(root.resolve()):

            raise SynchronisationError(
                "Generated link escapes the project boundary."
            )

        repository_path = target.relative_to(
            root.resolve()
        ).as_posix()

        if not is_allowed_path(repository_path):

            raise SynchronisationError(
                f"Unapproved generated link: {repository_path}"
            )

        if not target.exists():

            raise SynchronisationError(
                f"Broken generated link: {repository_path}"
            )


def validate_evidence_output(
    content: str,
    expected_numbers: list[int],
) -> None:
    """Check that the screenshot register retains continuous numbering."""

    pattern = re.compile(
        r"^### Figure[ \t]+(\d+)\.",
        re.MULTILINE,
    )

    numbers = [
        int(match.group(1))
        for match in pattern.finditer(content)
    ]

    if numbers != expected_numbers:

        raise SynchronisationError(
            "Generated screenshot document contains missing, "
            "duplicate or incorrectly ordered figures."
        )


def build_change_plan(
    root: Path,
    selected_targets: list[str] | None = None,
) -> list[DocumentChange]:
    """Build and validate proposed changes without writing files."""

    metadata = load_metadata(root)
    inventory = build_inventory(root)

    generator = MarkdownGenerator(
        metadata,
        inventory,
    )

    validate_all(
        metadata,
        inventory,
        available_sections=generator.available_sections,
    )

    defaults = metadata.targets["defaults"]
    targets = metadata.targets["targets"]

    registered = {
        target["file"]
        for target in targets
    }

    if selected_targets:

        unknown = set(selected_targets) - registered

        if unknown:

            raise SynchronisationError(
                "Unknown documentation targets: "
                + ", ".join(sorted(unknown))
            )

    changes = []

    for target in targets:

        filename = target["file"]

        if (
            selected_targets
            and filename not in selected_targets
        ):
            continue

        path = resolve_project_path(
            root,
            filename,
        )

        if path != (root / filename).absolute():

            raise SynchronisationError(
                f"Unexpected resolved document path: {filename}"
            )

        raw = path.read_bytes()

        content, encoding, marker = decode_document(raw)

        strategy = target.get(
            "strategy",
            defaults["strategy"],
        )

        placement = target.get(
            "placement",
            defaults["placement"],
        )

        block = render_managed_block(
            generator,
            target,
            strategy,
        )

        validate_generated_links(
            root,
            path,
            block,
        )

        updated = update_managed_block(
            content,
            block,
            placement,
            strategy,
        )

        updated = reconcile_document(
            updated,
            metadata,
            target,
        )

        if strategy == "append_evidence":

            validate_evidence_output(
                updated,
                [
                    record["number"]
                    for record in metadata.evidence["evidence"]
                ],
            )

        updated_bytes = (
            marker + updated.encode(encoding)
        )

        if updated_bytes != raw:

            changes.append(
                DocumentChange(
                    filename=filename,
                    path=path,
                    original_bytes=raw,
                    updated_bytes=updated_bytes,
                    original_text=content,
                    updated_text=updated,
                )
            )

    return changes


def atomic_write(path: Path, content: bytes) -> None:
    """Replace an individual file using a temporary local file."""

    temporary_path = None

    existing_mode = stat.S_IMODE(
        path.stat().st_mode
    )

    try:

        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=path.parent,
            prefix=".documentation-sync-",
            suffix=".tmp",
            delete=False,
        ) as temporary:

            temporary.write(content)
            temporary.flush()

            os.fsync(temporary.fileno())

            temporary_path = Path(temporary.name)

        os.chmod(
            temporary_path,
            existing_mode,
        )

        os.replace(
            temporary_path,
            path,
        )

    finally:

        if temporary_path is not None:

            if temporary_path.exists():
                temporary_path.unlink()


def verify_original(change: DocumentChange) -> None:
    """Detect changes made after the synchronisation plan was built."""

    if change.path.read_bytes() != change.original_bytes:

        raise SynchronisationError(
            f"Document changed during execution: {change.filename}"
        )


def apply_changes(
    changes: list[DocumentChange],
) -> Path | None:
    """Back up and apply the reviewed documentation changes."""

    if not changes:
        return None

    for change in changes:
        verify_original(change)

    backup_root = Path(
        tempfile.mkdtemp(
            prefix="cloudops-documentation-backup-",
        )
    )

    for change in changes:

        backup = backup_root / change.filename

        backup.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        backup.write_bytes(
            change.original_bytes
        )

    applied = []

    try:

        for change in changes:

            verify_original(change)

            atomic_write(
                change.path,
                change.updated_bytes,
            )

            applied.append(change)

    except Exception as error:

        recovery_errors = []

        for change in reversed(applied):

            try:

                if (
                    change.path.read_bytes()
                    == change.updated_bytes
                ):

                    atomic_write(
                        change.path,
                        change.original_bytes,
                    )

                else:

                    recovery_errors.append(
                        change.filename
                    )

            except OSError:

                recovery_errors.append(
                    change.filename
                )

        details = (
            "; recovery requires review: "
            + ", ".join(recovery_errors)
            if recovery_errors
            else "; applied changes rolled back"
        )

        raise SynchronisationError(
            f"Documentation update failed: {error}"
            f"{details}; backup: {backup_root}"
        ) from error

    return backup_root


def show_diff(change: DocumentChange) -> None:
    """Display a proposed Markdown change."""

    lines = difflib.unified_diff(
        change.original_text.splitlines(),
        change.updated_text.splitlines(),
        fromfile=f"before/{change.filename}",
        tofile=f"after/{change.filename}",
        lineterm="",
    )

    for line in lines:
        print(line)


def main() -> int:
    """Run the documentation synchronisation command."""

    parser = argparse.ArgumentParser(
        description="CloudOps ServiceDesk documentation synchronisation."
    )

    modes = parser.add_mutually_exclusive_group()

    modes.add_argument(
        "--check",
        action="store_true",
        help="Exit with an error when documentation is outdated.",
    )

    modes.add_argument(
        "--apply",
        action="store_true",
        help="Apply validated documentation changes.",
    )

    parser.add_argument(
        "--diff",
        action="store_true",
        help="Display proposed content changes.",
    )

    parser.add_argument(
        "--target",
        action="append",
        help="Limit generation to a registered documentation file.",
    )

    args = parser.parse_args()

    try:

        changes = build_change_plan(
            PROJECT_ROOT,
            args.target,
        )

        if not changes:

            print("Documentation is synchronized.")
            return 0

        print("Documentation changes:", len(changes))

        for change in changes:

            print(f"UPDATE: {change.filename}")

            if args.diff:
                show_diff(change)

        if args.check:

            print("DOCUMENTATION CONSISTENCY: FAILED")
            return 1

        if args.apply:

            backup = apply_changes(changes)

            print(f"Backup location: {backup}")
            print(f"Documents updated: {len(changes)}")
            print("DOCUMENTATION SYNCHRONISATION: COMPLETED")

        else:

            print("PREVIEW ONLY: No documentation files modified.")
            print("Review the proposed changes before using --apply.")

        return 0

    except (
        MetadataError,
        InventoryError,
        ValidationError,
        GenerationError,
        SynchronisationError,
        ReconciliationError,
        OSError,
        UnicodeError,
    ) as error:

        print(
            f"ERROR: {error}",
            file=sys.stderr,
        )

        return 2


if __name__ == "__main__":
    raise SystemExit(main())