"""Regression tests for pre-commit documentation protection."""

import subprocess
import unittest

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from scripts.documentation.pre_commit import (
    run_pre_commit,
    unstaged_paths,
)


MODULE = "scripts.documentation.pre_commit"


class PreCommitTests(unittest.TestCase):

    def setUp(self):

        self.root = Path.cwd()

        self.output = patch("builtins.print")

        self.output.start()

        self.addCleanup(self.output.stop)

    def test_unstaged_changes_block_commit(self):

        with patch(
            f"{MODULE}.unstaged_paths",
            return_value=["app/main.py"],
        ), patch(
            f"{MODULE}.build_change_plan",
        ) as plan:

            result = run_pre_commit(self.root)

        self.assertEqual(result, 1)

        plan.assert_not_called()

    def test_outdated_documentation_synchronises_and_pauses(self):

        changes = [
            SimpleNamespace(filename="README.md")
        ]

        with patch(
            f"{MODULE}.unstaged_paths",
            return_value=[],
        ), patch(
            f"{MODULE}.build_change_plan",
            return_value=changes,
        ), patch(
            f"{MODULE}.apply_changes",
            return_value=Path("backup"),
        ) as apply:

            result = run_pre_commit(self.root)

        self.assertEqual(result, 1)

        apply.assert_called_once_with(changes)

    def test_consistent_documentation_runs_tests(self):

        with patch(
            f"{MODULE}.unstaged_paths",
            return_value=[],
        ), patch(
            f"{MODULE}.build_change_plan",
            return_value=[],
        ), patch(
            f"{MODULE}.subprocess.run",
            return_value=subprocess.CompletedProcess([], 0),
        ) as command:

            result = run_pre_commit(self.root)

        self.assertEqual(result, 0)

        self.assertIn(
            "unittest",
            command.call_args.args[0],
        )

    def test_failed_regression_tests_block_commit(self):

        with patch(
            f"{MODULE}.unstaged_paths",
            return_value=[],
        ), patch(
            f"{MODULE}.build_change_plan",
            return_value=[],
        ), patch(
            f"{MODULE}.subprocess.run",
            return_value=subprocess.CompletedProcess([], 1),
        ):

            result = run_pre_commit(self.root)

        self.assertEqual(result, 1)

    def test_unstaged_and_untracked_path_detection(self):

        responses = [
            subprocess.CompletedProcess(
                [],
                0,
                stdout=b"app/main.py\0",
            ),
            subprocess.CompletedProcess(
                [],
                0,
                stdout=b"docs/new-document.md\0",
            ),
        ]

        with patch(
            f"{MODULE}.subprocess.run",
            side_effect=responses,
        ):

            paths = unstaged_paths(self.root)

        self.assertEqual(
            paths,
            [
                "app/main.py",
                "docs/new-document.md",
            ],
        )


if __name__ == "__main__":
    unittest.main()
