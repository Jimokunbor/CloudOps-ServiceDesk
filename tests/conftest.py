import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.roles import UserRole
from app.core.status import TicketStatus
from app.db.base import Base
from app.models.ticket import Ticket
from app.models.user import User


@pytest.fixture
def ticket_database():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(
        engine,
        tables=[User.__table__, Ticket.__table__],
    )

    with Session(engine) as db:
        users = {}

        for name, role in {
            "user": UserRole.USER,
            "other": UserRole.USER,
            "technician": UserRole.TECHNICIAN,
            "manager": UserRole.MANAGER,
            "admin": UserRole.ADMIN,
        }.items():
            users[name] = User(
                full_name=name,
                email=f"{name}@example.com",
                password_hash="synthetic-test-hash",
                role=role,
                is_active=True,
            )

        db.add_all(users.values())
        db.flush()

        def make_ticket(
            title,
            owner,
            ticket_status,
            assignee=None,
        ):
            return Ticket(
                title=title,
                description="Synthetic integration test ticket",
                priority="Medium",
                created_by=users[owner].id,
                assigned_to=(
                    users[assignee].id if assignee else None
                ),
                status=ticket_status,
            )

        tickets = {
            "user_own": make_ticket(
                "user_own",
                "user",
                TicketStatus.ASSIGNED,
                "technician",
            ),
            "other_own": make_ticket(
                "other_own",
                "other",
                TicketStatus.NEW,
            ),
            "technician_own": make_ticket(
                "technician_own",
                "technician",
                TicketStatus.NEW,
            ),
            "technician_assigned": make_ticket(
                "technician_assigned",
                "other",
                TicketStatus.IN_PROGRESS,
                "technician",
            ),
            "manager_own": make_ticket(
                "manager_own",
                "manager",
                TicketStatus.RESOLVED,
            ),
            "admin_own": make_ticket(
                "admin_own",
                "admin",
                TicketStatus.CLOSED,
            ),
        }

        db.add_all(tickets.values())
        db.commit()

        yield db, users, tickets

    engine.dispose()
