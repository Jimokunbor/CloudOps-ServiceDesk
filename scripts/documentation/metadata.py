"""Load the CloudOps ServiceDesk documentation metadata registries."""

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


SUPPORTED_SCHEMA_VERSION = 1

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class MetadataError(RuntimeError):
    """Raised when a documentation metadata registry is invalid."""


@dataclass(frozen=True)
class MetadataBundle:
    """Container for the documentation metadata registries."""

    root: Path
    project: dict[str, Any]
    evidence: dict[str, Any]
    targets: dict[str, Any]


def unique_json_object(
    pairs: list[tuple[str, Any]],
) -> dict[str, Any]:
    """Reject duplicate keys when loading a JSON object."""

    result = {}

    for key, value in pairs:

        if key in result:
            raise MetadataError(
                f"Duplicate JSON key detected: {key}"
            )

        result[key] = value

    return result


def resolve_project_path(
    root: Path,
    relative_path: str,
) -> Path:
    """Resolve a relative path within the project boundary."""

    root = root.resolve()

    requested_path = Path(relative_path)

    if requested_path.is_absolute() or requested_path.drive:
        raise MetadataError(
            f"Absolute paths are not permitted: {relative_path}"
        )

    resolved_path = (root / requested_path).resolve()

    if not resolved_path.is_relative_to(root):
        raise MetadataError(
            f"Path escapes the project boundary: {relative_path}"
        )

    return resolved_path


def load_registry(
    root: Path,
    filename: str,
    required_fields: dict[str, type],
) -> dict[str, Any]:
    """Load and perform basic structural checks on a registry."""

    registry_path = resolve_project_path(
        root,
        f"docs/metadata/{filename}",
    )

    if not registry_path.is_file():
        raise MetadataError(
            f"Metadata registry not found: {filename}"
        )

    try:

        content = registry_path.read_text(
            encoding="utf-8-sig"
        )

        data = json.loads(
            content,
            object_pairs_hook=unique_json_object,
        )

    except (OSError, UnicodeError, json.JSONDecodeError) as error:

        raise MetadataError(
            f"Unable to load {filename}: {error}"
        ) from error

    except MetadataError as error:

        raise MetadataError(
            f"Invalid metadata in {filename}: {error}"
        ) from error

    if not isinstance(data, dict):
        raise MetadataError(
            f"Invalid root object in {filename}"
        )

    version = data.get("schema_version")

    if (
        type(version) is not int
        or version != SUPPORTED_SCHEMA_VERSION
    ):
        raise MetadataError(
            f"Unsupported schema version in {filename}: {version}"
        )

    for field, expected_type in required_fields.items():

        if field not in data:
            raise MetadataError(
                f"Missing required field '{field}' in {filename}"
            )

        if not isinstance(data[field], expected_type):
            raise MetadataError(
                f"Invalid field type for '{field}' in {filename}"
            )

    return data


def load_metadata(
    root: Path = PROJECT_ROOT,
) -> MetadataBundle:
    """Load all documentation metadata registries."""

    root = root.resolve()

    project = load_registry(
        root,
        "project.json",
        {
            "project": dict,
            "roadmap": dict,
            "checkpoint": dict,
            "milestones": list,
            "documentation_requirements": list,
        },
    )

    evidence = load_registry(
        root,
        "evidence.json",
        {
            "historical_source": str,
            "evidence": list,
        },
    )

    targets = load_registry(
        root,
        "targets.json",
        {
            "defaults": dict,
            "targets": list,
        },
    )

    return MetadataBundle(
        root=root,
        project=project,
        evidence=evidence,
        targets=targets,
    )