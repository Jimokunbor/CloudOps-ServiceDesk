"""Reconcile current documentation status and preserve revision history."""

import re


class ReconciliationError(ValueError):
    """Raised when controlled documentation reconciliation fails."""


STATUS_LABELS = {
    "planned": "Planned",
    "in_progress": "In progress",
    "implemented": "Implemented",
    "validated": "Validated",
    "completed": "Completed",
    "accepted": "Accepted",
    "accepted_with_residual_risk": "Accepted with residual risk",
}


def find_section_body(
    content: str,
    heading: str,
) -> tuple[int, int]:
    """Locate a unique main documentation section."""

    pattern = re.compile(
        rf"^{re.escape(heading)}\r?$",
        re.MULTILINE,
    )

    matches = list(pattern.finditer(content))

    if len(matches) != 1:

        raise ReconciliationError(
            f"Missing or ambiguous section: {heading}"
        )

    start = matches[0].end()

    if content[start:start + 1] == "\n":
        start += 1

    next_heading = re.search(
        r"^#{1,2}[ \t]+",
        content[start:],
        re.MULTILINE,
    )

    end = (
        start + next_heading.start()
        if next_heading
        else len(content)
    )

    return start, end


def render_evidence_status(
    metadata,
    milestone_ids: list[str],
) -> str:
    """Generate evidence status from verified project metadata."""

    records = metadata.evidence["evidence"]

    if not records:

        raise ReconciliationError(
            "The evidence registry is empty."
        )

    numbers = [
        record["number"]
        for record in records
    ]

    milestones = {
        milestone["id"]: milestone
        for milestone in metadata.project["milestones"]
    }

    lines = [
        f"I have registered {len(numbers)} technical evidence records, "
        f"covering Figures {min(numbers)}-{max(numbers)}.",
        "",
        f"The next available evidence number is {max(numbers) + 1}.",
        "",
        "### Current Validation Status",
        "",
    ]

    for identifier in milestone_ids:

        if identifier not in milestones:

            raise ReconciliationError(
                f"Unknown milestone: {identifier}"
            )

        milestone = milestones[identifier]

        status = milestone["status"]

        label = STATUS_LABELS.get(
            status,
            status.replace("_", " ").capitalize(),
        )

        scope = milestone.get("acceptance_scope")

        if scope:
            label += f" ({scope} scope)"

        lines.append(
            f"- **{milestone['name']}:** {label}."
        )

    lines.extend([
        "",
        "### Outstanding Validation and Planned Work",
        "",
    ])

    outstanding = []

    for identifier in milestone_ids:

        milestone = milestones[identifier]

        for item in milestone.get("outstanding", []):

            if item not in outstanding:
                outstanding.append(item)

    if outstanding:

        for item in outstanding:
            lines.append(f"- {item.rstrip('.')}.")

    else:

        lines.append(
            "No outstanding activities are recorded "
            "for the selected milestones."
        )

    lines.extend([
        "",
        "I continue to follow the established project roadmap "
        "for planned implementation activities.",
        "",
        "I only record milestones as completed when their "
        "implementation and validation have been confirmed.",
    ])

    return "\n".join(lines)


def reconcile_status_section(
    content: str,
    heading: str,
    legacy_content: str,
    generated_content: str,
) -> str:
    """Replace an approved legacy section or managed status block."""

    begin = "<!-- BEGIN GENERATED: current-status -->"

    end = "<!-- END GENERATED: current-status -->"

    start, finish = find_section_body(
        content,
        heading,
    )

    existing = content[start:finish]

    normalized = existing.replace(
        "\r\n",
        "\n",
    ).strip()

    begin_count = content.count(begin)

    end_count = content.count(end)

    if begin_count == 0 and end_count == 0:

        expected = legacy_content.replace(
            "\r\n",
            "\n",
        ).strip()

        if normalized != expected:

            raise ReconciliationError(
                f"Unexpected legacy content in {heading}. "
                "Manual review is required."
            )

    elif begin_count == 1 and end_count == 1:

        if not (
            normalized.startswith(begin)
            and normalized.endswith(end)
        ):

            raise ReconciliationError(
                "Unexpected content outside the managed status block."
            )

    else:

        raise ReconciliationError(
            "Missing or duplicate managed status boundaries."
        )

    newline = (
        "\r\n"
        if "\r\n" in content
        else "\n"
    )

    block = (
        f"{begin}\n\n"
        f"{generated_content}\n\n"
        f"{end}"
    ).replace("\n", newline)

    return (
        content[:start]
        + newline
        + block
        + (newline * 2 if finish < len(content) else newline)
        + content[finish:]
    )


def reconcile_revision_history(
    content: str,
    heading: str,
    revisions: list[dict],
) -> str:
    """Append explicitly registered revisions without rewriting history."""

    start, finish = find_section_body(
        content,
        heading,
    )

    newline = (
        "\r\n"
        if "\r\n" in content
        else "\n"
    )

    body = content[start:finish]

    lines = body.splitlines()

    table_indices = [
        index
        for index, line in enumerate(lines)
        if line.strip().startswith("|")
    ]

    if len(table_indices) < 2:

        raise ReconciliationError(
            "Revision history table was not found."
        )

    first = table_indices[0]

    last = table_indices[-1]

    table = [
        line
        for line in lines[first:last + 1]
        if line.strip()
    ]

    registered = {}

    for line in table[2:]:

        cells = line.strip().strip("|").split("|")

        if len(cells) != 2:

            raise ReconciliationError(
                "Unexpected revision history table structure."
            )

        version = cells[0].strip()

        description = cells[1].strip()

        if version in registered:

            raise ReconciliationError(
                f"Duplicate existing revision: {version}"
            )

        registered[version] = description

    requested = set()

    for revision in revisions:

        version = revision["version"].strip()

        description = revision["description"].strip()

        if not version or not description:

            raise ReconciliationError(
                "Revision details must not be empty."
            )

        if any(
            character in version or character in description
            for character in ("|", "\r", "\n")
        ):

            raise ReconciliationError(
                f"Invalid Markdown revision entry: {version}"
            )

        if version in requested:

            raise ReconciliationError(
                f"Duplicate registered revision: {version}"
            )

        requested.add(version)

        if version in registered:

            if registered[version] != description:

                raise ReconciliationError(
                    f"Conflicting revision description: {version}"
                )

            continue

        table.append(
            f"| {version} | {description} |"
        )

        registered[version] = description

    updated_lines = (
        lines[:first]
        + table
        + lines[last + 1:]
    )

    updated_body = (
        newline.join(updated_lines).rstrip("\r\n")
        + (newline * 2 if finish < len(content) else newline)
    )

    return (
        content[:start]
        + updated_body
        + content[finish:]
    )


def reconcile_document(
    content: str,
    metadata,
    target: dict,
) -> str:
    """Apply registered reconciliation rules to a document."""

    configuration = target.get("reconciliation")

    if configuration is None:
        return content

    updated = content

    status = configuration.get("status")

    if status:

        generated = render_evidence_status(
            metadata,
            status["milestone_ids"],
        )

        updated = reconcile_status_section(
            updated,
            status["heading"],
            status["legacy_content"],
            generated,
        )

    revision_history = configuration.get(
        "revision_history"
    )

    if revision_history:

        updated = reconcile_revision_history(
            updated,
            revision_history["heading"],
            revision_history["entries"],
        )

    return updated