"""Regression tests for documentation requirements traceability."""

import unittest

from scripts.documentation.validators import (
    ValidationError,
    validate_documentation_requirements,
)


class RequirementsTraceabilityTests(unittest.TestCase):
    """Validate individual documentation requirements."""

    def setUp(self):

        self.requirements = [
            {
                "id": f"DOC-{number:03d}",
                "requirement": "Example requirement",
                "status": "validated",
                "verification": "Automated validation passed.",
            }
            for number in range(1, 6)
        ]

    def test_valid_requirements_are_accepted(self):

        validate_documentation_requirements(
            self.requirements
        )

    def test_duplicate_requirement_is_rejected(self):

        records = (
            self.requirements
            + [self.requirements[0].copy()]
        )

        with self.assertRaises(ValidationError):

            validate_documentation_requirements(records)

    def test_missing_requirement_is_rejected(self):

        with self.assertRaises(ValidationError):

            validate_documentation_requirements(
                self.requirements[:-1]
            )

    def test_invalid_requirement_status_is_rejected(self):

        self.requirements[0]["status"] = "unknown"

        with self.assertRaises(ValidationError):

            validate_documentation_requirements(
                self.requirements
            )

    def test_missing_verification_is_rejected(self):

        self.requirements[0]["verification"] = ""

        with self.assertRaises(ValidationError):

            validate_documentation_requirements(
                self.requirements
            )

    def test_invalid_requirement_identifier_is_rejected(self):

        self.requirements[0]["id"] = "INVALID"

        with self.assertRaises(ValidationError):

            validate_documentation_requirements(
                self.requirements
            )


if __name__ == "__main__":
    unittest.main()
