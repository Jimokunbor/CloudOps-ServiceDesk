"""Validate CloudOps ServiceDesk documentation consistency."""

import re
from pathlib import Path
from typing import Any

from scripts.documentation.inventory import (
    SourceInventory,
    is_allowed_path,
    read_source_text,
)

from scripts.documentation.metadata import (
    MetadataBundle,
    resolve_project_path,
)


class ValidationError(RuntimeError):
    """Raised when documentation consistency validation fails."""


VALID_MILESTONE_STATUSES = {
    "planned",
    "in_progress",
    "implemented",
    "previously_validated",
    "validated",
    "completed",
    "pending_review",
    "accepted_with_residual_risk",
}

REVISION_HEADING_PATTERN = re.compile(
    r"^#{1,6}[ \t]+"
    r"(?:\d+(?:\.\d+)*\.?[ \t]+)?"
    r"Revision History[ \t]*\r?$",
    re.MULTILINE | re.IGNORECASE,
)

IDENTIFIER_PATTERN = re.compile(
    r"^[a-z][a-z0-9_-]*$"
)


def require(condition: bool, message: str) -> None:
    """Stop validation when a required condition is not satisfied."""

    if not condition:
        raise ValidationError(message)


def validate_evidence(
    metadata: MetadataBundle,
) -> None:
    """Validate evidence numbering, filenames and physical files."""

    records = metadata.evidence["evidence"]

    require(
        bool(records),
        "The evidence registry is empty.",
    )

    numbers = []
    registered_paths = []

    for record in records:

        number = record.get("number")
        relative_path = record.get("path")

        require(
            type(number) is int and number > 0,
            "An evidence record has an invalid number.",
        )

        require(
            isinstance(relative_path, str) and bool(relative_path),
            f"Figure {number} has an invalid evidence path.",
        )

        require(
            relative_path.startswith("screenshots/"),
            f"Figure {number} is outside the screenshot directory.",
        )

        path = resolve_project_path(
            metadata.root,
            relative_path,
        )

        require(
            path.is_file(),
            f"Missing evidence file: {relative_path}",
        )

        match = re.match(r"^(\d+)-", path.name)

        require(
            match is not None
            and int(match.group(1)) == number,
            f"Incorrect filename numbering for Figure {number}.",
        )

        require(
            path.suffix.lower() == ".png",
            f"Unsupported evidence format for Figure {number}.",
        )

        require(
            record.get("display") in {"image", "reference"},
            f"Invalid display type for Figure {number}.",
        )

        require(
            isinstance(record.get("title"), str)
            and bool(record["title"].strip()),
            f"Missing title for Figure {number}.",
        )

        require(
            isinstance(record.get("caption_markdown"), str)
            and bool(record["caption_markdown"].strip()),
            f"Missing description for Figure {number}.",
        )

        require(
            isinstance(record.get("verification"), str)
            and bool(record["verification"].strip()),
            f"Missing verification status for Figure {number}.",
        )

        numbers.append(number)
        registered_paths.append(relative_path)

    require(
        len(numbers) == len(set(numbers)),
        "Duplicate evidence numbers detected.",
    )

    require(
        len(registered_paths) == len(set(registered_paths)),
        "Duplicate evidence paths detected.",
    )

    require(
        numbers == list(range(1, max(numbers) + 1)),
        "Evidence numbering is not continuous.",
    )

    evidence_root = metadata.root / "screenshots"

    actual_paths = {
        file.relative_to(metadata.root).as_posix()
        for file in evidence_root.rglob("*")
        if file.is_file()
        and not file.is_symlink()
        and file.suffix.lower() == ".png"
        and re.match(r"^\d+-", file.name)
    }

    require(
        set(registered_paths) == actual_paths,
        "Registered evidence and physical screenshot files differ.",
    )


def validate_documentation_requirements(
    requirements: list,
) -> None:
    """Validate documentation requirement traceability."""

    require(
        isinstance(requirements, list),
        "Documentation requirements must be a list.",
    )

    identifiers = []

    for requirement in requirements:

        require(
            isinstance(requirement, dict),
            "Invalid documentation requirement record.",
        )

        identifier = requirement.get("id")

        require(
            isinstance(identifier, str)
            and re.fullmatch(r"DOC-[0-9]{3}", identifier) is not None,
            "Invalid documentation requirement identifier.",
        )

        identifiers.append(identifier)

        require(
            requirement.get("status") in {
                "planned",
                "in_progress",
                "validated",
            },
            f"Invalid documentation requirement status: {identifier}",
        )

        for field in ("requirement", "verification"):

            value = requirement.get(field)

            require(
                isinstance(value, str) and bool(value.strip()),
                f"Missing {field}: {identifier}",
            )

    require(
        len(identifiers) == len(set(identifiers)),
        "Duplicate documentation requirement identifiers.",
    )

    require(
        {
            "DOC-001",
            "DOC-002",
            "DOC-003",
            "DOC-004",
            "DOC-005",
        }.issubset(identifiers),
        "Established documentation requirements are missing.",
    )


def validate_project(
    metadata: MetadataBundle,
) -> None:
    """Validate roadmap and milestone consistency."""

    project = metadata.project

    validate_documentation_requirements(
        project["documentation_requirements"]
    )

    roadmap = project["roadmap"]
    checkpoint = project["checkpoint"]
    milestones = project["milestones"]

    total_phases = roadmap.get("total_phases")

    require(
        type(total_phases) is int and total_phases == 14,
        "The original fourteen-phase roadmap must be preserved.",
    )

    roadmap_path = resolve_project_path(
        metadata.root,
        roadmap["source"],
    )

    require(
        roadmap_path.is_file(),
        "The authoritative roadmap document is missing.",
    )

    evidence_numbers = {
        record["number"]
        for record in metadata.evidence["evidence"]
    }

    identifiers = []

    for milestone in milestones:

        identifier = milestone.get("id")

        require(
            isinstance(identifier, str)
            and bool(IDENTIFIER_PATTERN.fullmatch(identifier)),
            "A milestone identifier is invalid.",
        )

        identifiers.append(identifier)

        require(
            milestone.get("status") in VALID_MILESTONE_STATUSES,
            f"Invalid milestone status: {identifier}",
        )

        phases = milestone.get("phases", [])

        require(
            bool(phases),
            f"Missing roadmap phases: {identifier}",
        )

        for phase in phases:

            require(
                type(phase) is int
                and 1 <= phase <= total_phases,
                f"Invalid roadmap phase: {identifier}",
            )

        for filename in milestone.get("source_paths", []):

            require(
                is_allowed_path(filename),
                f"Unapproved source reference: {filename}",
            )

            path = resolve_project_path(
                metadata.root,
                filename,
            )

            require(
                path.is_file(),
                f"Missing source reference: {filename}",
            )

        for figure in milestone.get("evidence", []):

            require(
                type(figure) is int
                and figure in evidence_numbers,
                f"Unknown evidence reference in {identifier}: {figure}",
            )

    require(
        len(identifiers) == len(set(identifiers)),
        "Duplicate milestone identifiers detected.",
    )

    require(
        checkpoint.get("current_milestone") in identifiers,
        "The current development milestone is not registered.",
    )


def find_insertion_point(
    content: str,
    placement: Any,
) -> int:
    """Locate a unique and approved documentation insertion point."""

    if placement == "end_of_document":
        return len(content)

    if placement == "before_revision_history":

        matches = list(
            REVISION_HEADING_PATTERN.finditer(content)
        )

    elif isinstance(placement, dict):

        heading = placement.get("before_heading")

        require(
            isinstance(heading, str) and bool(heading),
            "An exact insertion heading is required.",
        )

        pattern = re.compile(
            rf"^{re.escape(heading)}\r?$",
            re.MULTILINE,
        )

        matches = list(pattern.finditer(content))

    else:

        raise ValidationError(
            f"Unsupported placement strategy: {placement}"
        )

    require(
        len(matches) == 1,
        "The documentation insertion point is missing or ambiguous.",
    )

    return matches[0].start()


def validate_targets(
    metadata: MetadataBundle,
    available_sections: set[str] | None = None,
) -> None:
    """Validate document destinations and insertion rules."""

    targets = metadata.targets["targets"]
    defaults = metadata.targets["defaults"]

    registered_files = []

    for target in targets:

        filename = target["file"]

        path = resolve_project_path(
            metadata.root,
            filename,
        )

        require(
            path.is_file() and path.suffix.lower() == ".md",
            f"Invalid documentation target: {filename}",
        )

        registered_files.append(filename)

        strategy = target.get(
            "strategy",
            defaults["strategy"],
        )

        require(
            strategy in {"managed_block", "append_evidence"},
            f"Unsupported target strategy: {filename}",
        )

        sections = target.get("sections", [])

        require(
            bool(sections),
            f"No generated sections registered: {filename}",
        )

        require(
            len(sections) == len(set(sections)),
            f"Duplicate generated sections: {filename}",
        )

        for section in sections:

            require(
                isinstance(section, str)
                and bool(IDENTIFIER_PATTERN.fullmatch(section)),
                f"Invalid section identifier: {filename}",
            )

            if available_sections is not None:

                require(
                    section in available_sections,
                    f"Generator unavailable: {section}",
                )

        placement = target.get(
            "placement",
            defaults["placement"],
        )

        content = read_source_text(path)

        try:

            find_insertion_point(
                content,
                placement,
            )

        except ValidationError as error:

            raise ValidationError(
                f"{filename}: {error}"
            ) from error

        if strategy == "append_evidence":

            require(
                sections == ["evidence_register"],
                "The append evidence strategy requires an evidence register.",
            )

            start = target.get("first_managed_figure")

            require(
                type(start) is int and start > 0,
                "Invalid first managed figure number.",
            )

    require(
        len(registered_files) == len(set(registered_files)),
        "Duplicate documentation destinations detected.",
    )

    numbered_documents = {
        path.relative_to(metadata.root).as_posix()
        for path in (
            metadata.root / "docs" / "readme"
        ).glob("*.md")
        if re.match(r"^\d+-", path.name)
    }

    require(
        numbered_documents.issubset(set(registered_files)),
        "One or more numbered documents are not registered.",
    )


def validate_inventory(
    inventory: SourceInventory,
) -> None:
    """Validate basic inventory consistency and path restrictions."""

    for filename in inventory.files:

        require(
            is_allowed_path(filename),
            f"Unapproved inventory path: {filename}",
        )

    require(
        len(inventory.files) == len(set(inventory.files)),
        "Duplicate repository inventory files.",
    )

    route_identifiers = [
        (
            route["method"],
            route["declared_path"],
        )
        for route in inventory.api_routes
        if route["declared_path"] is not None
    ]

    require(
        len(route_identifiers) == len(set(route_identifiers)),
        "Duplicate API route declarations detected.",
    )


def validate_all(
    metadata: MetadataBundle,
    inventory: SourceInventory,
    available_sections: set[str] | None = None,
) -> None:
    """Execute the complete documentation consistency validation."""

    validate_evidence(metadata)

    validate_project(metadata)

    validate_targets(
        metadata,
        available_sections,
    )

    validate_inventory(inventory)