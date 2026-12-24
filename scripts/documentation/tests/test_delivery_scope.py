"""Regression tests for controlled application delivery."""

import unittest

from scripts.documentation.delivery_scope import (
    changed_files,
    requires_delivery,
)


class DeliveryScopeTests(unittest.TestCase):

    def test_documentation_only_push(self):

        self.assertFalse(
            requires_delivery(
                "push",
                [
                    "README.md",
                    "docs/metadata/project.json",
                    "screenshots/01-backend/example.png",
                    "scripts/documentation/sync_docs.py",
                    "scripts/README.md",
                    ".github/workflows/documentation.yml",
                ],
            )
        )

    def test_application_source_change(self):

        self.assertTrue(
            requires_delivery(
                "push",
                ["app/main.py"],
            )
        )

    def test_mixed_repository_changes(self):

        self.assertTrue(
            requires_delivery(
                "push",
                ["README.md", "app/api/ticket.py"],
            )
        )

    def test_dependency_changes(self):

        self.assertTrue(
            requires_delivery(
                "push",
                ["requirements.txt"],
            )
        )

    def test_docker_configuration_changes(self):

        for path in [
            ".dockerignore",
            "docker/app/Dockerfile",
            "docker-compose.yml",
        ]:

            with self.subTest(path=path):

                self.assertTrue(
                    requires_delivery("push", [path])
                )

    def test_delivery_workflow_changes(self):

        self.assertTrue(
            requires_delivery(
                "push",
                [".github/workflows/ci.yml"],
            )
        )

    def test_manual_delivery(self):

        self.assertTrue(
            requires_delivery("workflow_dispatch")
        )

    def test_pull_request_does_not_publish(self):

        self.assertFalse(
            requires_delivery("pull_request")
        )

    def test_unknown_change_scope_preserves_delivery(self):

        self.assertTrue(
            requires_delivery("push", None)
        )

        self.assertTrue(
            requires_delivery("push", [])
        )

    def test_invalid_commit_reference(self):

        self.assertIsNone(
            changed_files(
                "invalid",
                "invalid",
            )
        )


if __name__ == "__main__":
    unittest.main()
