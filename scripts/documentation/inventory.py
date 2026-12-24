"""Extract technical inventory from CloudOps ServiceDesk source files."""

import ast
import codecs
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from scripts.documentation.metadata import (
    PROJECT_ROOT,
    resolve_project_path,
)


class InventoryError(RuntimeError):
    """Raised when repository inventory extraction fails."""


@dataclass(frozen=True)
class SourceInventory:
    """Structured inventory of repository implementation declarations."""

    files: tuple[str, ...]
    dependencies: tuple[dict[str, str], ...]
    api_routes: tuple[dict[str, Any], ...]
    python_classes: tuple[dict[str, str], ...]
    enum_members: tuple[dict[str, str], ...]
    environment_variables: tuple[str, ...]
    terraform_resources: tuple[dict[str, str], ...]
    migrations: tuple[str, ...]
    workflows: tuple[str, ...]
    dockerfiles: tuple[str, ...]
    compose_services: tuple[str, ...]


EXCLUDED_DIRECTORIES = {
    ".git",
    ".venv",
    "venv",
    ".terraform",
    ".vscode",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    "logs",
}

APPROVED_DIRECTORIES = {
    ".github",
    "alembic",
    "ansible",
    "app",
    "database",
    "diagrams",
    "docker",
    "docs",
    "kubernetes",
    "monitoring",
    "nginx",
    "screenshots",
    "scripts",
    "terraform",
    "tests",
}

APPROVED_ROOT_FILES = {
    ".dockerignore",
    ".gitignore",
    "alembic.ini",
    "docker-compose.yml",
    "LICENSE",
    "README.md",
    "requirements.txt",
    "requirements-dev.txt",
}

SENSITIVE_SUFFIXES = (
    ".pem",
    ".key",
    ".p12",
    ".pfx",
    ".tfstate",
    ".tfplan",
    ".log",
    ".db",
    ".sqlite",
    ".sqlite3",
)

HTTP_METHODS = {
    "get",
    "post",
    "put",
    "patch",
    "delete",
    "head",
    "options",
    "trace",
}



def read_source_text(path: Path) -> str:
    """Read approved source files using their declared Unicode encoding."""

    try:
        raw = path.read_bytes()

        if raw.startswith(
            (codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)
        ):
            return raw.decode("utf-32")

        if raw.startswith(
            (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)
        ):
            return raw.decode("utf-16")

        return raw.decode("utf-8-sig")

    except (OSError, UnicodeError) as error:

        raise InventoryError(
            f"Unable to read source file: {path.name}"
        ) from error


def is_allowed_path(relative_path: str) -> bool:
    """Determine whether a path is permitted in the inventory."""

    path = Path(relative_path)
    parts = path.parts

    if not parts:
        return False

    if path.is_absolute() or ".." in parts:
        return False

    if any(part.lower() in EXCLUDED_DIRECTORIES for part in parts):
        return False

    name = path.name.lower()

    if name == ".env" or name.startswith(".env."):
        return False

    if name.endswith(SENSITIVE_SUFFIXES):
        return False

    if ".tfstate." in name:
        return False

    if name.endswith((".tfvars", ".tfvars.json")):
        return False

    if len(parts) == 1:
        return relative_path in APPROVED_ROOT_FILES

    return parts[0] in APPROVED_DIRECTORIES


def discover_repository_files(root: Path) -> tuple[str, ...]:
    """Discover tracked and non-ignored project files through Git."""

    try:
        result = subprocess.run(
            [
                "git",
                "ls-files",
                "--cached",
                "--others",
                "--exclude-standard",
                "-z",
            ],
            cwd=root,
            capture_output=True,
            check=True,
        )

        candidates = result.stdout.decode("utf-8").split("\0")

    except (
        OSError,
        UnicodeError,
        subprocess.CalledProcessError,
    ) as error:

        raise InventoryError(
            "Unable to inspect Git repository files."
        ) from error

    files = set()

    for candidate in candidates:

        if not candidate or not is_allowed_path(candidate):
            continue

        resolved = resolve_project_path(root, candidate)

        original = root / candidate

        if original.is_symlink():
            continue

        if resolved.is_file():
            files.add(candidate)

    return tuple(sorted(files))


def inspect_dependencies(
    root: Path,
) -> tuple[dict[str, str], ...]:
    """Extract pinned Python dependency declarations."""

    dependencies = []

    pattern = re.compile(
        r"^([A-Za-z0-9_.-]+)==([A-Za-z0-9_.!+-]+)$"
    )

    for filename in (
        "requirements.txt",
        "requirements-dev.txt",
    ):

        path = resolve_project_path(root, filename)

        for line in read_source_text(path).splitlines():

            match = pattern.fullmatch(line.strip())

            if match:

                dependencies.append({
                    "name": match.group(1),
                    "version": match.group(2),
                    "source": filename,
                })

    return tuple(dependencies)


def parse_python_file(root: Path, filename: str) -> ast.Module:
    """Parse Python source without executing it."""

    path = resolve_project_path(root, filename)

    try:

        return ast.parse(
            read_source_text(path),
            filename=filename,
        )

    except (OSError, UnicodeError, SyntaxError) as error:

        raise InventoryError(
            f"Unable to parse Python source: {filename}"
        ) from error


def string_literal(node: ast.AST | None) -> str | None:
    """Return a literal string without evaluating arbitrary code."""

    if isinstance(node, ast.Constant):

        if isinstance(node.value, str):
            return node.value

    return None


def inspect_api_routes(
    root: Path,
    files: tuple[str, ...],
) -> tuple[dict[str, Any], ...]:
    """Extract statically declared FastAPI route information."""

    routes = []

    for filename in files:

        if not (
            filename == "app/main.py"
            or filename.startswith("app/api/")
        ):
            continue

        if not filename.endswith(".py"):
            continue

        tree = parse_python_file(root, filename)

        routers = {}

        if filename == "app/main.py":
            routers["app"] = ""

        for node in tree.body:

            if not isinstance(node, ast.Assign):
                continue

            if not isinstance(node.value, ast.Call):
                continue

            function = node.value.func

            constructor = (
                function.id
                if isinstance(function, ast.Name)
                else function.attr
                if isinstance(function, ast.Attribute)
                else None
            )

            if constructor != "APIRouter":
                continue

            prefix = ""

            for keyword in node.value.keywords:

                if keyword.arg == "prefix":
                    prefix = string_literal(keyword.value)

            for target in node.targets:

                if isinstance(target, ast.Name):
                    routers[target.id] = prefix

        for node in tree.body:

            if not isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef),
            ):
                continue

            for decorator in node.decorator_list:

                if not isinstance(decorator, ast.Call):
                    continue

                function = decorator.func

                if not isinstance(function, ast.Attribute):
                    continue

                if function.attr not in HTTP_METHODS:
                    continue

                if not isinstance(function.value, ast.Name):
                    continue

                router = function.value.id

                if router not in routers:
                    continue

                declared_path = (
                    string_literal(decorator.args[0])
                    if decorator.args
                    else None
                )

                if declared_path is None:

                    for keyword in decorator.keywords:

                        if keyword.arg == "path":
                            declared_path = string_literal(
                                keyword.value
                            )

                prefix = routers[router]

                route_path = (
                    prefix + declared_path
                    if prefix is not None
                    and declared_path is not None
                    else None
                )

                routes.append({
                    "method": function.attr.upper(),
                    "declared_path": route_path,
                    "handler": node.name,
                    "source": filename,
                })

    return tuple(routes)


def inspect_python_declarations(
    root: Path,
    files: tuple[str, ...],
) -> tuple[
    tuple[dict[str, str], ...],
    tuple[dict[str, str], ...],
]:
    """Extract class names and literal enum members."""

    classes = []
    enum_members = []

    for filename in files:

        if not (
            filename.startswith("app/")
            and filename.endswith(".py")
        ):
            continue

        tree = parse_python_file(root, filename)

        for node in tree.body:

            if not isinstance(node, ast.ClassDef):
                continue

            classes.append({
                "name": node.name,
                "source": filename,
            })

            bases = {
                base.id
                if isinstance(base, ast.Name)
                else base.attr
                if isinstance(base, ast.Attribute)
                else ""
                for base in node.bases
            }

            if not bases.intersection(
                {"Enum", "StrEnum", "IntEnum"}
            ):
                continue

            for statement in node.body:

                if not isinstance(statement, ast.Assign):
                    continue

                value = string_literal(statement.value)

                if value is None:
                    continue

                for target in statement.targets:

                    if isinstance(target, ast.Name):

                        enum_members.append({
                            "enum": node.name,
                            "name": target.id,
                            "value": value,
                            "source": filename,
                        })

    return tuple(classes), tuple(enum_members)


def inspect_environment_variables(
    root: Path,
) -> tuple[str, ...]:
    """Extract environment variable names without reading values."""

    tree = parse_python_file(root, "app/config.py")

    names = set()

    for node in ast.walk(tree):

        if not isinstance(node, ast.Call):
            continue

        function = node.func

        if not isinstance(function, ast.Attribute):
            continue

        if function.attr != "getenv" or not node.args:
            continue

        value = string_literal(node.args[0])

        if value and re.fullmatch(r"[A-Z][A-Z0-9_]*", value):
            names.add(value)

    return tuple(sorted(names))


def inspect_terraform_resources(
    root: Path,
    files: tuple[str, ...],
) -> tuple[dict[str, str], ...]:
    """Extract Terraform resource declarations from approved HCL files."""

    resources = []

    pattern = re.compile(
        r'^\s*resource\s+"([^"]+)"\s+"([^"]+)"\s*\{',
        re.MULTILINE,
    )

    for filename in files:

        if not (
            filename.startswith("terraform/")
            and filename.endswith(".tf")
        ):
            continue

        path = resolve_project_path(root, filename)

        content = read_source_text(path)

        for match in pattern.finditer(content):

            resources.append({
                "type": match.group(1),
                "name": match.group(2),
                "source": filename,
            })

    return tuple(resources)


def inspect_compose_services(
    root: Path,
) -> tuple[str, ...]:
    """Extract service names from the current Compose file layout."""

    path = resolve_project_path(root, "docker-compose.yml")

    services = []
    inside_services = False

    for line in read_source_text(path).splitlines():

        if line.strip() == "services:" and not line.startswith(" "):

            inside_services = True
            continue

        if not inside_services:
            continue

        if not line.strip() or line.lstrip().startswith("#"):
            continue

        if not line.startswith(" "):
            break

        match = re.fullmatch(
            r"  ([A-Za-z0-9_.-]+):\s*",
            line,
        )

        if match:
            services.append(match.group(1))

    return tuple(services)


def build_inventory(
    root: Path = PROJECT_ROOT,
) -> SourceInventory:
    """Build the complete source-derived technical inventory."""

    root = root.resolve()

    files = discover_repository_files(root)

    classes, enum_members = inspect_python_declarations(
        root,
        files,
    )

    return SourceInventory(
        files=files,
        dependencies=inspect_dependencies(root),
        api_routes=inspect_api_routes(root, files),
        python_classes=classes,
        enum_members=enum_members,
        environment_variables=inspect_environment_variables(root),
        terraform_resources=inspect_terraform_resources(
            root,
            files,
        ),
        migrations=tuple(
            filename
            for filename in files
            if filename.startswith("alembic/versions/")
            and filename.endswith(".py")
        ),
        workflows=tuple(
            filename
            for filename in files
            if filename.startswith(".github/workflows/")
            and filename.endswith((".yml", ".yaml"))
        ),
        dockerfiles=tuple(
            filename
            for filename in files
            if Path(filename).name in {
                "Dockerfile",
                "Dockerfile.test",
            }
        ),
        compose_services=inspect_compose_services(root),
    )