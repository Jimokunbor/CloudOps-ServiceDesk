"""Generate Markdown content from project metadata and source inventory."""

from collections import Counter
from html import escape
from pathlib import PurePosixPath
from typing import Any
from urllib.parse import quote
import posixpath

from scripts.documentation.metadata import MetadataBundle
from scripts.documentation.inventory import SourceInventory


class GenerationError(RuntimeError):
    """Raised when a documentation section cannot be generated."""


def markdown_cell(value: Any) -> str:
    """Format a value for safe inclusion in a Markdown table."""

    text = escape(str(value), quote=False)

    return (
        text.replace("|", r"\|")
        .replace("\r", " ")
        .replace("\n", " ")
    )


def markdown_table(
    headers: list[str],
    rows: list[list[Any]],
) -> str:
    """Create a Markdown table from structured data."""

    if not rows:
        return "No matching declarations were identified."

    lines = [
        "| " + " | ".join(
            markdown_cell(header) for header in headers
        ) + " |",

        "| " + " | ".join(
            "---" for _ in headers
        ) + " |",
    ]

    for row in rows:

        if len(row) != len(headers):
            raise GenerationError(
                "Markdown table column count mismatch."
            )

        lines.append(
            "| " + " | ".join(
                markdown_cell(value) for value in row
            ) + " |"
        )

    return "\n".join(lines)


def relative_markdown_link(
    document: str,
    destination: str,
) -> str:
    """Generate an encoded relative Markdown link."""

    parent = posixpath.dirname(document) or "."

    relative = posixpath.relpath(
        destination,
        start=parent,
    )

    return quote(relative, safe="/-._~")


class MarkdownGenerator:
    """Generate reusable documentation sections."""

    SECTION_TITLES = {
        "project_summary": "Project summary",
        "milestone_status": "Registered milestone status",
        "technology_stack": "Technology and dependency inventory",
        "requirements_traceability": "Documentation automation requirements",
        "architecture_inventory": "Source-derived architecture inventory",
        "repository_structure": "Repository inventory",
        "api_inventory": "API declarations",
        "authentication_inventory": "Authentication inventory",
        "ticket_workflow": "Ticket workflow declarations",
        "database_inventory": "Database implementation inventory",
        "migration_inventory": "Database migration inventory",
        "security_status": "Security development status",
        "devops_inventory": "DevOps inventory",
        "infrastructure_inventory": "Terraform resource declarations",
        "deployment_inventory": "Deployment configuration inventory",
        "ai_inventory": "AI implementation inventory",
        "roadmap_status": "Roadmap milestone status",
        "development_checkpoint": "Development checkpoint",
        "runtime_requirements": "Pinned dependency requirements",
        "environment_inventory": "Environment configuration inventory",
        "license_inventory": "Project licensing information",
        "evidence_register": "Implementation evidence",
        "aws_delivery_status": "AWS container delivery status",
        "automation_inventory": "Automation script inventory",
    }

    def __init__(
        self,
        metadata: MetadataBundle,
        inventory: SourceInventory,
    ):

        self.metadata = metadata
        self.inventory = inventory

    @property
    def available_sections(self) -> set[str]:
        """Return the implemented documentation section identifiers."""

        return set(self.SECTION_TITLES)

    def milestone(self, identifier: str) -> dict[str, Any]:
        """Retrieve an individual registered milestone."""

        for milestone in self.metadata.project["milestones"]:

            if milestone["id"] == identifier:
                return milestone

        raise GenerationError(
            f"Milestone not found: {identifier}"
        )

    def route_table(
        self,
        routes: list[dict[str, Any]],
    ) -> str:
        """Generate a table of statically declared API routes."""

        return markdown_table(
            ["Method", "Declared path", "Handler", "Source"],
            [
                [
                    route["method"],
                    route["declared_path"]
                    or "Dynamic declaration — unresolved",
                    route["handler"],
                    route["source"],
                ]
                for route in routes
            ],
        )

    def project_summary(self) -> str:

        project = self.metadata.project["project"]

        return markdown_table(
            ["Project property", "Registered value"],
            [
                ["Name", project["name"]],
                ["Identifier", project["identifier"]],
                ["Version", project["version"]],
                ["License", project["license"]],
                [
                    "Roadmap phases",
                    self.metadata.project["roadmap"]["total_phases"],
                ],
            ],
        )

    def milestone_status(self) -> str:

        return markdown_table(
            ["Milestone", "Roadmap phases", "Status", "Outstanding"],
            [
                [
                    milestone["name"],
                    ", ".join(
                        str(phase)
                        for phase in milestone["phases"]
                    ),
                    milestone["status"].replace("_", " "),
                    "; ".join(
                        milestone.get("outstanding", [])
                    ) or "Not specified",
                ]
                for milestone in self.metadata.project["milestones"]
            ],
        )

    def technology_stack(self) -> str:

        return self.runtime_requirements()

    def requirements_traceability(self) -> str:
        """Generate individual requirement verification status."""

        return markdown_table(
            [
                "Identifier",
                "Requirement",
                "Validation status",
                "Verification",
            ],
            [
                [
                    requirement["id"],
                    requirement["requirement"],
                    requirement["status"].replace("_", " "),
                    requirement["verification"],
                ]
                for requirement in
                self.metadata.project["documentation_requirements"]
            ],
        )

    def architecture_inventory(self) -> str:

        return markdown_table(
            ["Source-derived component", "Count"],
            [
                ["API route declarations", len(self.inventory.api_routes)],
                ["Python classes", len(self.inventory.python_classes)],
                ["Database migrations", len(self.inventory.migrations)],
                ["Docker Compose services", len(self.inventory.compose_services)],
                ["Terraform resources", len(self.inventory.terraform_resources)],
                ["GitHub Actions workflows", len(self.inventory.workflows)],
            ],
        ) + (
            "\n\nSource declarations do not establish "
            "live deployment or operational acceptance."
        )

    def repository_structure(self) -> str:

        counts = Counter()

        for filename in self.inventory.files:

            parts = PurePosixPath(filename).parts

            location = (
                parts[0]
                if len(parts) > 1
                else "Repository root"
            )

            counts[location] += 1

        return markdown_table(
            ["Location", "Discovered files"],
            [
                [location, count]
                for location, count
                in sorted(counts.items())
            ],
        )

    def api_inventory(self) -> str:

        return self.route_table(
            list(self.inventory.api_routes)
        ) + (
            "\n\nThis inventory represents static route declarations. "
            "Runtime OpenAPI validation remains a separate activity."
        )

    def authentication_inventory(self) -> str:

        routes = [
            route
            for route in self.inventory.api_routes
            if route["source"] == "app/api/auth.py"
        ]

        roles = [
            member
            for member in self.inventory.enum_members
            if member["source"] == "app/core/roles.py"
        ]

        return (
            self.route_table(routes)
            + "\n\n"
            + markdown_table(
                ["Role enum", "Declared value"],
                [
                    [member["name"], member["value"]]
                    for member in roles
                ],
            )
            + "\n\nRoute presence does not establish "
            "complete authorization enforcement."
        )

    def ticket_workflow(self) -> str:

        routes = [
            route
            for route in self.inventory.api_routes
            if route["source"] == "app/api/ticket.py"
        ]

        statuses = [
            member
            for member in self.inventory.enum_members
            if member["source"] == "app/core/status.py"
            or member["source"] == "app/models/ticket.py"
        ]

        return (
            markdown_table(
                ["Enum", "Member", "Declared value"],
                [
                    [
                        member["enum"],
                        member["name"],
                        member["value"],
                    ]
                    for member in statuses
                ],
            )
            + "\n\n"
            + self.route_table(routes)
            + "\n\nDeclared statuses are not proof that "
            "every workflow transition has been validated."
        )

    def database_inventory(self) -> str:

        models = [
            item
            for item in self.inventory.python_classes
            if item["source"].startswith("app/models/")
        ]

        return markdown_table(
            ["Model declaration", "Source"],
            [
                [model["name"], model["source"]]
                for model in models
            ],
        ) + (
            "\n\nDatabase models are source declarations. "
            "Live schema consistency requires separate validation."
        )

    def migration_inventory(self) -> str:

        return markdown_table(
            ["Migration file"],
            [
                [filename]
                for filename in self.inventory.migrations
            ],
        )

    def security_status(self) -> str:

        milestones = [
            self.milestone("amazon-ecr"),
            self.milestone("application-security-remediation"),
        ]

        return markdown_table(
            ["Security milestone", "Status", "Outstanding"],
            [
                [
                    milestone["name"],
                    milestone["status"].replace("_", " "),
                    "; ".join(
                        milestone.get("outstanding", [])
                    ) or "Not specified",
                ]
                for milestone in milestones
            ],
        ) + (
            "\n\nDevelopment-stage acceptance does not "
            "establish production security acceptance."
        )

    def devops_inventory(self) -> str:

        return markdown_table(
            ["Component", "Source"],
            [
                ["GitHub Actions workflow", filename]
                for filename in self.inventory.workflows
            ]
            + [
                ["Container definition", filename]
                for filename in self.inventory.dockerfiles
            ],
        )

    def infrastructure_inventory(self) -> str:

        counts = Counter(
            resource["type"]
            for resource in self.inventory.terraform_resources
        )

        return markdown_table(
            ["Terraform resource type", "Declaration count"],
            [
                [resource_type, count]
                for resource_type, count
                in sorted(counts.items())
            ],
        ) + (
            "\n\nThese counts represent Terraform source "
            "declarations, not currently deployed resources."
        )

    def deployment_inventory(self) -> str:

        return (
            markdown_table(
                ["Docker Compose service"],
                [
                    [service]
                    for service in self.inventory.compose_services
                ],
            )
            + "\n\n"
            + self.aws_delivery_status()
        )

    def ai_inventory(self) -> str:

        routes = [
            route
            for route in self.inventory.api_routes
            if route["source"] == "app/api/ai.py"
        ]

        return self.route_table(routes) + (
            "\n\nAI interface declarations do not establish "
            "live external provider inference."
        )

    def roadmap_status(self) -> str:

        return self.milestone_status()

    def development_checkpoint(self) -> str:

        checkpoint = self.metadata.project["checkpoint"]

        return markdown_table(
            ["Checkpoint property", "Recorded value"],
            [
                ["Engineering phase", checkpoint["engineering_phase"]],
                ["Documentation phase", checkpoint["documentation_phase"]],
                ["Current milestone", checkpoint["current_milestone"]],
                ["Last reviewed", checkpoint["last_reviewed"]],
            ],
        )

    def runtime_requirements(self) -> str:

        return markdown_table(
            ["Dependency", "Pinned version", "Requirements file"],
            [
                [
                    dependency["name"],
                    dependency["version"],
                    dependency["source"],
                ]
                for dependency in self.inventory.dependencies
            ],
        )

    def environment_inventory(self) -> str:

        return markdown_table(
            ["Environment variable"],
            [
                [variable]
                for variable in self.inventory.environment_variables
            ],
        ) + (
            "\n\nOnly variable names are extracted. "
            "Confidential configuration values are excluded."
        )

    def license_inventory(self) -> str:

        license_name = self.metadata.project["project"]["license"]

        return (
            f"Registered project license: **{markdown_cell(license_name)}**.\n\n"
            "The original repository LICENSE file remains "
            "the authoritative legal document."
        )

    def aws_delivery_status(self) -> str:

        delivery = self.metadata.project[
            "checkpoint"
        ]["latest_delivery"]

        milestone = self.milestone("amazon-ecr")

        return markdown_table(
            ["Delivery property", "Recorded value"],
            [
                ["ECR repository", delivery["registry"]],
                ["AWS region", delivery["region"]],
                ["Source commit", delivery["source_commit"]],
                ["Workflow run ID", delivery["workflow_run_id"]],
                [
                    "Milestone status",
                    milestone["status"].replace("_", " "),
                ],
            ],
        ) + (
            "\n\nRegistry publication does not establish "
            "production application deployment."
        )

    def automation_inventory(self) -> str:

        scripts = [
            filename
            for filename in self.inventory.files
            if filename.startswith("scripts/")
            and filename.endswith((".py", ".sh"))
            and "/tests/" not in filename
        ]

        return markdown_table(
            ["Automation source file"],
            [
                [filename]
                for filename in scripts
            ],
        ) + (
            "\n\nScript presence does not establish "
            "successful operational execution."
        )

    def evidence_register(
        self,
        target: dict[str, Any],
    ) -> str:

        records = self.metadata.evidence["evidence"]
        starting_figure = target["first_managed_figure"]

        sections = []

        for record in records:

            number = record["number"]

            if number < starting_figure:
                continue

            link = relative_markdown_link(
                target["file"],
                record["path"],
            )

            prefix = (
                "!"
                if record["display"] == "image"
                else ""
            )

            alt_text = record["alt_text"].replace(
                "]", r"\]"
            )

            sections.append(
                f"### Figure {number:03d}. {record['title']}\n\n"
                f"{record['caption_markdown']}\n\n"
                f"{prefix}[{alt_text}]({link})"
            )

        return "\n\n".join(sections)

    def render_section(
        self,
        section: str,
        target: dict[str, Any],
    ) -> str:
        """Generate an approved documentation section."""

        if section not in self.available_sections:

            raise GenerationError(
                f"Unsupported documentation generator: {section}"
            )

        if section == "evidence_register":
            return self.evidence_register(target)

        generator = getattr(self, section)

        content = generator()

        return (
            f"### {self.SECTION_TITLES[section]}\n\n"
            f"{content}"
        )