import pytest

from fastapi import HTTPException
from pydantic import ValidationError

from app.core.status import TicketStatus
from app.models.ticket import Ticket
from app.schemas.ticket import (
    TicketAssign,
    TicketCreate,
    TicketStatusUpdate,
    TicketUpdate,
)
from app.services.ticket_service import (
    assign_ticket,
    create_ticket,
    delete_ticket,
    update_ticket,
    update_ticket_status,
)


@pytest.mark.parametrize(
    "role",
    ["user", "technician", "manager", "admin"],
)
def test_authorized_ticket_creation(ticket_database, role):
    db, users, tickets = ticket_database

    ticket = create_ticket(
        db,
        TicketCreate(
            title="New test ticket",
            description="Synthetic security test",
        ),
        users[role],
    )

    assert ticket.created_by == users[role].id
    assert ticket.status == TicketStatus.NEW


@pytest.mark.parametrize(
    "role,ticket_name,expected_status",
    [
        ("other", "other_own", 200),
        ("user", "user_own", 403),
        ("user", "other_own", 404),
        ("technician", "user_own", 200),
        ("technician", "technician_own", 200),
        ("technician", "other_own", 404),
        ("manager", "other_own", 200),
        ("admin", "other_own", 200),
    ],
)
def test_ticket_edit_permissions(
    ticket_database,
    role,
    ticket_name,
    expected_status,
):
    db, users, tickets = ticket_database

    ticket = tickets[ticket_name]
    original_title = ticket.title
    original_status = ticket.status

    payload = TicketUpdate(
        title="Updated title",
        description="Updated description",
        priority="High",
    )

    if expected_status == 200:
        updated = update_ticket(
            db, ticket.id, payload, users[role],
        )

        assert updated.title == "Updated title"
        assert updated.status == original_status

    else:
        with pytest.raises(HTTPException) as exc:
            update_ticket(
                db, ticket.id, payload, users[role],
            )

        assert exc.value.status_code == expected_status

        db.refresh(ticket)

        assert ticket.title == original_title
        assert ticket.status == original_status


@pytest.mark.parametrize(
    "role,allowed",
    [
        ("user", False),
        ("technician", False),
        ("manager", False),
        ("admin", True),
    ],
)
def test_ticket_deletion_permissions(
    ticket_database,
    role,
    allowed,
):
    db, users, tickets = ticket_database

    ticket_id = tickets["user_own"].id

    if allowed:
        delete_ticket(db, ticket_id, users[role])

        assert db.get(Ticket, ticket_id) is None

    else:
        with pytest.raises(HTTPException) as exc:
            delete_ticket(db, ticket_id, users[role])

        assert exc.value.status_code == 403
        assert db.get(Ticket, ticket_id) is not None


@pytest.mark.parametrize(
    "role,allowed",
    [
        ("user", False),
        ("technician", False),
        ("manager", True),
        ("admin", True),
    ],
)
def test_assignment_permissions(
    ticket_database,
    role,
    allowed,
):
    db, users, tickets = ticket_database

    ticket = tickets["other_own"]

    payload = TicketAssign(
        technician_id=users["technician"].id,
    )

    if allowed:
        result = assign_ticket(
            db, ticket.id, payload, users[role],
        )

        assert result.assigned_to == users["technician"].id
        assert result.status == TicketStatus.ASSIGNED

    else:
        with pytest.raises(HTTPException) as exc:
            assign_ticket(
                db, ticket.id, payload, users[role],
            )

        assert exc.value.status_code == 403

        db.refresh(ticket)

        assert ticket.assigned_to is None
        assert ticket.status == TicketStatus.NEW


@pytest.mark.parametrize(
    "assignee",
    ["disabled_technician", "manager"],
)
def test_invalid_assignees_are_rejected(
    ticket_database,
    assignee,
):
    db, users, tickets = ticket_database

    if assignee == "disabled_technician":
        users["technician"].is_active = False
        db.commit()

        assignee_id = users["technician"].id

    else:
        assignee_id = users["manager"].id

    ticket = tickets["other_own"]

    with pytest.raises(HTTPException) as exc:
        assign_ticket(
            db,
            ticket.id,
            TicketAssign(technician_id=assignee_id),
            users["admin"],
        )

    assert exc.value.status_code == 400

    db.refresh(ticket)

    assert ticket.assigned_to is None
    assert ticket.status == TicketStatus.NEW


@pytest.mark.parametrize(
    "ticket_name",
    ["manager_own", "admin_own"],
)
def test_completed_tickets_cannot_be_reassigned(
    ticket_database,
    ticket_name,
):
    db, users, tickets = ticket_database

    with pytest.raises(HTTPException) as exc:
        assign_ticket(
            db,
            tickets[ticket_name].id,
            TicketAssign(
                technician_id=users["technician"].id,
            ),
            users["admin"],
        )

    assert exc.value.status_code == 400


@pytest.mark.parametrize(
    "role,target,expected_status",
    [
        ("technician", TicketStatus.IN_PROGRESS, 200),
        ("manager", TicketStatus.IN_PROGRESS, 200),
        ("admin", TicketStatus.IN_PROGRESS, 200),
        ("user", TicketStatus.IN_PROGRESS, 403),
        ("other", TicketStatus.IN_PROGRESS, 404),
        ("technician", TicketStatus.CLOSED, 400),
    ],
)
def test_ticket_status_permissions(
    ticket_database,
    role,
    target,
    expected_status,
):
    db, users, tickets = ticket_database

    ticket = tickets["user_own"]
    original_status = ticket.status

    payload = TicketStatusUpdate(status=target)

    if expected_status == 200:
        result = update_ticket_status(
            db, ticket.id, payload, users[role],
        )

        assert result.status == target

    else:
        with pytest.raises(HTTPException) as exc:
            update_ticket_status(
                db, ticket.id, payload, users[role],
            )

        assert exc.value.status_code == expected_status

        db.refresh(ticket)

        assert ticket.status == original_status


def test_status_update_cannot_bypass_assignment(
    ticket_database,
):
    db, users, tickets = ticket_database

    with pytest.raises(HTTPException) as exc:
        update_ticket_status(
            db,
            tickets["other_own"].id,
            TicketStatusUpdate(
                status=TicketStatus.ASSIGNED,
            ),
            users["admin"],
        )

    assert exc.value.status_code == 400


def test_general_edit_rejects_status_field():
    with pytest.raises(ValidationError):
        TicketUpdate(
            title="Unauthorized status change",
            description="Synthetic test",
            priority="High",
            status=TicketStatus.CLOSED,
        )
