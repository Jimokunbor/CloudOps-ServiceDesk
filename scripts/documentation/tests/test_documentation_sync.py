"""Automated regression tests for documentation synchronisation."""

import codecs
import json
import tempfile
import unittest

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from scripts.documentation.metadata import (
    MetadataError,
    resolve_project_path,
    unique_json_object,
)

from scripts.documentation.inventory import (
    is_allowed_path,
    read_source_text,
)

from scripts.documentation.reconciliation import (
    ReconciliationError,
    reconcile_document,
    reconcile_revision_history,
    reconcile_status_section,
    render_evidence_status,
)

from scripts.documentation.sync_docs import (
    DocumentChange,
    SynchronisationError,
    apply_changes,
    atomic_write,
    decode_document,
    update_managed_block,
    validate_evidence_output,
    validate_generated_links,
)


class MetadataTests(unittest.TestCase):
    """Validate metadata protection mechanisms."""

    def test_duplicate_json_keys_are_rejected(self):

        with self.assertRaises(MetadataError):

            json.loads(
                '{"name": "first", "name": "second"}',
                object_pairs_hook=unique_json_object,
            )

    def test_external_project_path_is_rejected(self):

        with tempfile.TemporaryDirectory() as directory:

            root = Path(directory).resolve()

            with self.assertRaises(MetadataError):

                resolve_project_path(
                    root,
                    "../outside.txt",
                )


class InventoryTests(unittest.TestCase):
    """Validate repository inventory safety and encoding."""

    def test_sensitive_paths_are_excluded(self):

        paths = [
            ".env",
            ".env.docker",
            "docker/postgres/.env",
            "terraform/terraform.tfstate",
            "terraform/terraform.tfvars",
            "logs/application.log",
            ".venv/example.py",
            "app/__pycache__/example.pyc",
        ]

        for path in paths:

            with self.subTest(path=path):

                self.assertFalse(
                    is_allowed_path(path)
                )

    def test_utf8_source_reading(self):

        with tempfile.TemporaryDirectory() as directory:

            path = Path(directory) / "requirements.txt"

            for newline in ("\n", "\r\n"):

                with self.subTest(newline=repr(newline)):

                    expected = f"example==1.0.0{newline}"

                    path.write_bytes(
                        expected.encode("utf-8")
                    )

                    self.assertEqual(
                        read_source_text(path),
                        expected,
                    )

    def test_utf16_source_reading(self):

        with tempfile.TemporaryDirectory() as directory:

            path = Path(directory) / "requirements.txt"

            for newline in ("\n", "\r\n"):

                with self.subTest(newline=repr(newline)):

                    expected = f"example==1.0.0{newline}"

                    path.write_bytes(
                        expected.encode("utf-16")
                    )

                    self.assertEqual(
                        read_source_text(path),
                        expected,
                    )


class ReconciliationTests(unittest.TestCase):
    """Validate controlled status and revision maintenance."""

    def test_legacy_status_reconciliation(self):

        original = (
            "# Document\n\n"
            "## Status\n\n"
            "Original status.\n\n"
            "## History\n\n"
            "Historical information.\n"
        )

        updated = reconcile_status_section(
            original,
            "## Status",
            "Original status.",
            "Updated status.",
        )

        self.assertIn(
            "Updated status.",
            updated,
        )

        self.assertNotIn(
            "Original status.",
            updated,
        )

        self.assertIn(
            "Historical information.",
            updated,
        )

    def test_unexpected_status_is_rejected(self):

        original = (
            "## Status\n\n"
            "Unexpected content.\n"
        )

        with self.assertRaises(ReconciliationError):

            reconcile_status_section(
                original,
                "## Status",
                "Expected content.",
                "Updated content.",
            )

    def test_status_reconciliation_is_idempotent(self):

        original = (
            "## Status\n\n"
            "Original status.\n"
        )

        first = reconcile_status_section(
            original,
            "## Status",
            "Original status.",
            "Updated status.",
        )

        second = reconcile_status_section(
            first,
            "## Status",
            "Original status.",
            "Updated status.",
        )

        self.assertEqual(first, second)

    def test_revision_history_preservation(self):

        original = (
            "## Revision History\n\n"
            "| Version | Description |\n"
            "| --- | --- |\n"
            "| 1.0 | Original release. |\n"
        )

        revisions = [
            {
                "version": "1.1",
                "description": "Documentation update.",
            }
        ]

        updated = reconcile_revision_history(
            original,
            "## Revision History",
            revisions,
        )

        self.assertIn(
            "| 1.0 | Original release. |",
            updated,
        )

        self.assertEqual(
            updated.count(
                "| 1.1 | Documentation update. |"
            ),
            1,
        )

        self.assertEqual(
            updated,
            reconcile_revision_history(
                updated,
                "## Revision History",
                revisions,
            ),
        )

    def test_conflicting_revision_is_rejected(self):

        original = (
            "## Revision History\n\n"
            "| Version | Description |\n"
            "| --- | --- |\n"
            "| 1.0 | Original release. |\n"
        )

        with self.assertRaises(ReconciliationError):

            reconcile_revision_history(
                original,
                "## Revision History",
                [
                    {
                        "version": "1.0",
                        "description": "Conflicting description.",
                    }
                ],
            )

    def test_revision_history_eof_formatting(self):

        original = (
            "## Revision History\n\n"
            "| Version | Description |\n"
            "| --- | --- |\n"
            "| 1.0 | Original release. |\n"
        )

        updated = reconcile_revision_history(
            original,
            "## Revision History",
            [
                {
                    "version": "1.1",
                    "description": "Formatting validation.",
                }
            ],
        )

        self.assertTrue(
            updated.endswith("\n")
        )

        self.assertFalse(
            updated.endswith("\n\n")
        )

    def test_unregistered_document_is_unchanged(self):

        original = "# Original document\n"

        self.assertEqual(
            reconcile_document(
                original,
                None,
                {},
            ),
            original,
        )

    def test_metadata_driven_evidence_status(self):

        metadata = SimpleNamespace(
            evidence={
                "evidence": [
                    {"number": 1},
                    {"number": 2},
                ]
            },
            project={
                "milestones": [
                    {
                        "id": "test-milestone",
                        "name": "Example Milestone",
                        "status": "accepted_with_residual_risk",
                        "acceptance_scope": "development",
                        "outstanding": [
                            "Production security acceptance"
                        ],
                    }
                ]
            },
        )

        result = render_evidence_status(
            metadata,
            ["test-milestone"],
        )

        self.assertIn(
            "Figures 1-2",
            result,
        )

        self.assertIn(
            "The next available evidence number is 3.",
            result,
        )

        self.assertIn(
            "Accepted with residual risk (development scope)",
            result,
        )

        self.assertIn(
            "Production security acceptance",
            result,
        )


class SynchronisationTests(unittest.TestCase):
    """Validate document generation and file protection."""

    def setUp(self):

        self.block = (
            "<!-- BEGIN GENERATED: documentation-sync -->\n\n"
            "Generated technical information.\n\n"
            "<!-- END GENERATED: documentation-sync -->"
        )

    def test_generated_section_insertion(self):

        original = (
            "# Document\n\n"
            "Original explanation.\n\n"
            "## Status\n\n"
            "Maintained.\n"
        )

        updated = update_managed_block(
            original,
            self.block,
            {"before_heading": "## Status"},
            "managed_block",
        )

        self.assertIn(
            "Original explanation.",
            updated,
        )

        self.assertIn(
            self.block,
            updated,
        )

        self.assertLess(
            updated.index(self.block),
            updated.index("## Status"),
        )

    def test_generated_section_idempotency(self):

        original = (
            "# Document\n\n"
            "## Status\n\n"
            "Maintained.\n"
        )

        placement = {
            "before_heading": "## Status"
        }

        first = update_managed_block(
            original,
            self.block,
            placement,
            "managed_block",
        )

        second = update_managed_block(
            first,
            self.block,
            placement,
            "managed_block",
        )

        self.assertEqual(first, second)

    def test_duplicate_generated_boundaries_are_rejected(self):

        original = (
            self.block
            + "\n\n"
            + self.block
        )

        with self.assertRaises(SynchronisationError):

            update_managed_block(
                original,
                self.block,
                "end_of_document",
                "managed_block",
            )

    def test_missing_generated_boundary_is_rejected(self):

        original = (
            "<!-- BEGIN GENERATED: documentation-sync -->\n"
            "Incomplete block.\n"
        )

        with self.assertRaises(SynchronisationError):

            update_managed_block(
                original,
                self.block,
                "end_of_document",
                "managed_block",
            )

    def test_generated_block_eof_formatting(self):

        updated = update_managed_block(
            "# Document\n",
            self.block,
            "end_of_document",
            "managed_block",
        )

        self.assertTrue(
            updated.endswith("\n")
        )

        self.assertFalse(
            updated.endswith("\n\n")
        )

    def test_utf8_bom_document_decoding(self):

        original = (
            codecs.BOM_UTF8
            + "# Document\n".encode("utf-8")
        )

        text, encoding, marker = decode_document(
            original
        )

        self.assertEqual(
            text,
            "# Document\n",
        )

        self.assertEqual(
            encoding,
            "utf-8",
        )

        self.assertEqual(
            marker,
            codecs.BOM_UTF8,
        )

    def test_evidence_numbering_validation(self):

        content = (
            "### Figure 1. First evidence\n\n"
            "### Figure 2. Second evidence\n"
        )

        validate_evidence_output(
            content,
            [1, 2],
        )

    def test_missing_evidence_number_is_rejected(self):

        content = (
            "### Figure 1. First evidence\n\n"
            "### Figure 3. Third evidence\n"
        )

        with self.assertRaises(SynchronisationError):

            validate_evidence_output(
                content,
                [1, 2, 3],
            )

    def test_duplicate_evidence_number_is_rejected(self):

        content = (
            "### Figure 1. First evidence\n\n"
            "### Figure 1. Duplicate evidence\n"
        )

        with self.assertRaises(SynchronisationError):

            validate_evidence_output(
                content,
                [1, 2],
            )

    def test_missing_generated_link_is_rejected(self):

        with tempfile.TemporaryDirectory() as directory:

            root = Path(directory).resolve()

            document = root / "README.md"

            with self.assertRaises(SynchronisationError):

                validate_generated_links(
                    root,
                    document,
                    "[Missing](docs/missing.md)",
                )

    def test_external_generated_link_is_rejected(self):

        with tempfile.TemporaryDirectory() as directory:

            root = Path(directory).resolve()

            document = root / "README.md"

            with self.assertRaises(SynchronisationError):

                validate_generated_links(
                    root,
                    document,
                    "[External](../outside.md)",
                )

    def test_concurrent_document_change_is_rejected(self):

        with tempfile.TemporaryDirectory() as directory:

            path = Path(directory) / "README.md"

            path.write_bytes(b"Changed externally.")

            change = DocumentChange(
                filename="README.md",
                path=path,
                original_bytes=b"Original.",
                updated_bytes=b"Updated.",
                original_text="Original.",
                updated_text="Updated.",
            )

            with self.assertRaises(SynchronisationError):

                apply_changes([change])

            self.assertEqual(
                path.read_bytes(),
                b"Changed externally.",
            )

    def test_failed_update_rolls_back_previous_changes(self):

        with tempfile.TemporaryDirectory() as directory:

            root = Path(directory)

            first_path = root / "first.md"
            second_path = root / "second.md"

            first_path.write_bytes(b"Original first.")
            second_path.write_bytes(b"Original second.")

            backup = root / "backup"
            backup.mkdir()

            changes = [
                DocumentChange(
                    filename="first.md",
                    path=first_path,
                    original_bytes=b"Original first.",
                    updated_bytes=b"Updated first.",
                    original_text="Original first.",
                    updated_text="Updated first.",
                ),
                DocumentChange(
                    filename="second.md",
                    path=second_path,
                    original_bytes=b"Original second.",
                    updated_bytes=b"Updated second.",
                    original_text="Original second.",
                    updated_text="Updated second.",
                ),
            ]

            def simulated_write(path, content):

                if (
                    path == second_path
                    and content == b"Updated second."
                ):
                    raise OSError("Simulated write failure")

                atomic_write(path, content)

            with patch(
                "scripts.documentation.sync_docs.tempfile.mkdtemp",
                return_value=str(backup),
            ):

                with patch(
                    "scripts.documentation.sync_docs.atomic_write",
                    side_effect=simulated_write,
                ):

                    with self.assertRaises(SynchronisationError):

                        apply_changes(changes)

            self.assertEqual(
                first_path.read_bytes(),
                b"Original first.",
            )

            self.assertEqual(
                second_path.read_bytes(),
                b"Original second.",
            )


if __name__ == "__main__":
    unittest.main()