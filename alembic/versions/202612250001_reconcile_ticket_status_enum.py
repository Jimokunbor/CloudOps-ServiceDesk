"""Reconcile PostgreSQL ticket status with the application model.

Revision ID: 202612250001
Revises: ddd8a716b418
Create Date: 2026-12-25
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "202612250001"
down_revision = "ddd8a716b418"
branch_labels = None
depends_on = None


LEGACY_STATUSES = (
    "NEW",
    "OPEN",
    "ASSIGNED",
    "PENDING",
    "IN_PROGRESS",
    "RESOLVED",
    "CLOSED",
)

CURRENT_STATUSES = (
    "NEW",
    "ASSIGNED",
    "IN_PROGRESS",
    "RESOLVED",
    "CLOSED",
)


def reconcile_enum(expected, target):
    """Replace the enum without changing stored ticket status values."""

    if op.get_context().as_sql:
        raise RuntimeError(
            "Online migration required for data integrity validation"
        )

    connection = op.get_bind()

    if connection.dialect.name != "postgresql":
        raise RuntimeError("PostgreSQL database required")

    connection.execute(
        sa.text("SET LOCAL lock_timeout = '5s'")
    )

    connection.execute(
        sa.text(
            "LOCK TABLE public.tickets IN ACCESS EXCLUSIVE MODE"
        )
    )

    inspector = sa.inspect(connection)

    enums = [
        enum for enum in inspector.get_enums(schema="public")
        if enum["name"] == "ticketstatus"
    ]

    if len(enums) != 1:
        raise RuntimeError("Ticket status enumeration not found")

    if tuple(enums[0]["labels"]) != expected:
        raise RuntimeError(
            "Unexpected existing ticket status enumeration"
        )

    columns = inspector.get_columns(
        "tickets",
        schema="public",
    )

    status_column = next(
        column for column in columns
        if column["name"] == "status"
    )

    if getattr(status_column["type"], "name", None) != "ticketstatus":
        raise RuntimeError("Unexpected ticket status column type")

    if status_column.get("default") is not None:
        raise RuntimeError(
            "Unexpected server default requires review"
        )

    query = sa.text(
        """
        SELECT COUNT(*)
        FROM public.tickets
        WHERE CAST(status AS TEXT) NOT IN :allowed
        """
    ).bindparams(
        sa.bindparam("allowed", expanding=True)
    )

    unsupported = connection.execute(
        query,
        {"allowed": list(target)},
    ).scalar_one()

    if unsupported:
        raise RuntimeError(
            "Unsupported ticket statuses detected. "
            "Migration stopped without modifying records."
        )

    connection.execute(
        sa.text(
            "ALTER TYPE public.ticketstatus "
            "RENAME TO ticketstatus_before_reconciliation"
        )
    )

    new_enum = postgresql.ENUM(
        *target,
        name="ticketstatus",
        schema="public",
    )

    new_enum.create(connection, checkfirst=False)

    connection.execute(
        sa.text(
            """
            ALTER TABLE public.tickets
            ALTER COLUMN status TYPE public.ticketstatus
            USING status::text::public.ticketstatus
            """
        )
    )

    connection.execute(
        sa.text(
            "DROP TYPE public.ticketstatus_before_reconciliation"
        )
    )


def upgrade() -> None:
    reconcile_enum(LEGACY_STATUSES, CURRENT_STATUSES)


def downgrade() -> None:
    reconcile_enum(CURRENT_STATUSES, LEGACY_STATUSES)
