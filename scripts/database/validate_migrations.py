# Automated PostgreSQL migration lifecycle validation.

import argparse
from uuid import uuid4

from alembic import command
from alembic.config import Config
from alembic.migration import MigrationContext
from alembic.autogenerate import compare_metadata
from sqlalchemy import create_engine, inspect, text

from app.db.database import engine
from app.db.base import Base
from app.models.user import User
from app.models.ticket import Ticket


PREVIOUS_REVISION = "ddd8a716b418"
RECONCILIATION_REVISION = "202612250001"

LEGACY_STATUSES = [
    "NEW", "OPEN", "ASSIGNED", "PENDING",
    "IN_PROGRESS", "RESOLVED", "CLOSED",
]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def revision(connection):
    return connection.execute(
        text("SELECT version_num FROM alembic_version")
    ).scalar_one()


def enum_labels(connection, name):
    return {
        item["name"]: item["labels"]
        for item in inspect(connection).get_enums(schema="public")
    }.get(name, [])


def fingerprints(connection):
    result = {}

    for table in ("users", "tickets"):
        result[table] = connection.execute(
            text(
                f"SELECT COALESCE("
                f"jsonb_agg(to_jsonb(t) ORDER BY t.id)::text, '[]') "
                f"FROM public.{table} AS t"
            )
        ).scalar_one()

    return result


def validate_schema(connection):

    context = MigrationContext.configure(
        connection,
        opts={
            "compare_type": True,
            "compare_server_default": True,
        },
    )

    require(
        not compare_metadata(context, Base.metadata),
        "Application model and database schema differ.",
    )

    require(
        enum_labels(connection, "ticketstatus")
        == list(Ticket.__table__.c.status.type.enums),
        "Ticket status enumeration differs.",
    )

    require(
        enum_labels(connection, "userrole")
        == list(User.__table__.c.role.type.enums),
        "User role enumeration differs.",
    )


def validate(database):

    require(
        database.startswith("cloudops_migration_validation_"),
        "Only dedicated migration validation databases are permitted.",
    )

    require(
        engine.url.host in ("localhost", "127.0.0.1", "::1"),
        "Non-local database connections are prohibited.",
    )

    require(
        engine.url.database in ("cloudops_db", database),
        "Unexpected database configuration.",
    )

    test_engine = create_engine(
        engine.url.set(database=database),
        echo=False,
        hide_parameters=True,
    )

    try:
        with test_engine.connect() as connection:

            transaction = connection.begin()

            try:
                actual = connection.execute(
                    text("SELECT current_database()")
                ).scalar_one()

                require(
                    actual == database,
                    "Incorrect validation database target.",
                )

                configuration = Config("alembic.ini")
                configuration.attributes["connection"] = connection

                tables = set(
                    inspect(connection).get_table_names(schema="public")
                )

                if tables == {"users", "tickets", "alembic_version"}:

                    for table in ("users", "tickets"):
                        count = connection.execute(
                            text(f"SELECT COUNT(*) FROM public.{table}")
                        ).scalar_one()

                        require(
                            count == 0,
                            "Validation database is not empty.",
                        )

                    command.downgrade(configuration, "base")

                else:
                    require(
                        not tables,
                        "Unexpected validation database contents.",
                    )

                print("Validation database isolation: PASSED")

                command.upgrade(
                    configuration,
                    PREVIOUS_REVISION,
                )

                require(
                    enum_labels(connection, "ticketstatus")
                    == LEGACY_STATUSES,
                    "Unexpected historical enumeration.",
                )

                print("Historical migration chain: PASSED")

                user_id = uuid4()
                ticket_id = uuid4()

                connection.execute(
                    text(
                        "INSERT INTO users "
                        "(id, full_name, email, password_hash, role, "
                        "is_active, created_at, updated_at) "
                        "VALUES (:id, 'Migration Test User', "
                        "'migration-test@example.com', "
                        "'synthetic-test-hash', 'USER', TRUE, "
                        "CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"
                    ),
                    {"id": user_id},
                )

                connection.execute(
                    text(
                        "INSERT INTO tickets "
                        "(id, title, description, status, priority, "
                        "created_by, created_at, updated_at) "
                        "VALUES (:id, 'Migration Test Ticket', "
                        "'Synthetic migration validation', "
                        "'NEW', 'Medium', :owner, "
                        "CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"
                    ),
                    {"id": ticket_id, "owner": user_id},
                )

                baseline = fingerprints(connection)

                for status in ("OPEN", "PENDING"):

                    rejected = False

                    try:
                        with connection.begin_nested():

                            connection.execute(
                                text(
                                    "UPDATE tickets SET status = "
                                    "CAST(:status AS public.ticketstatus)"
                                ),
                                {"status": status},
                            )

                            command.upgrade(
                                configuration,
                                RECONCILIATION_REVISION,
                            )

                            raise AssertionError(
                                "Unsupported status was accepted."
                            )

                    except RuntimeError as error:

                        if "Unsupported ticket statuses detected" not in str(error):
                            raise

                        rejected = True

                    require(
                        rejected,
                        "Unsupported status protection failed.",
                    )

                    require(
                        revision(connection) == PREVIOUS_REVISION,
                        "Failed migration changed the revision.",
                    )

                    require(
                        fingerprints(connection) == baseline,
                        "Failed migration changed existing records.",
                    )

                    print(f"{status} rejection and rollback: PASSED")

                command.upgrade(
                    configuration,
                    RECONCILIATION_REVISION,
                )

                require(
                    fingerprints(connection) == baseline,
                    "Upgrade changed existing records.",
                )

                print("Record-preserving upgrade: PASSED")

                command.downgrade(
                    configuration,
                    PREVIOUS_REVISION,
                )

                require(
                    fingerprints(connection) == baseline,
                    "Downgrade changed existing records.",
                )

                print("Record-preserving downgrade: PASSED")

                command.upgrade(configuration, "head")

                validate_schema(connection)

                print("Application model consistency: PASSED")

                command.downgrade(configuration, "base")

                require(
                    not {
                        "users", "tickets"
                    }.intersection(
                        inspect(connection).get_table_names(schema="public")
                    ),
                    "Application tables remain after downgrade.",
                )

                require(
                    not enum_labels(connection, "ticketstatus")
                    and not enum_labels(connection, "userrole"),
                    "Application enumerations remain after downgrade.",
                )

                print("Complete migration rollback: PASSED")

                command.upgrade(configuration, "head")

                validate_schema(connection)

                print("Complete database rebuild: PASSED")

                require(
                    transaction.is_active,
                    "Validation transaction was unexpectedly closed.",
                )

            finally:
                if transaction.is_active:
                    transaction.rollback()

            print("Temporary validation changes rolled back: PASSED")

    finally:
        test_engine.dispose()

    print("AUTOMATED POSTGRESQL MIGRATION VALIDATION: PASSED")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Validate the PostgreSQL migration lifecycle."
    )

    parser.add_argument("--database", required=True)

    arguments = parser.parse_args()

    validate(arguments.database)
