from uuid import uuid4

import pytest

from fastapi import HTTPException

from app.services.ticket_service import (
    get_all_tickets,
    get_dashboard_summary,
    get_my_tickets,
    get_visible_ticket_by_id,
)




ALL_TICKETS = {
    "user_own",
    "other_own",
    "technician_own",
    "technician_assigned",
    "manager_own",
    "admin_own",
}


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", {"user_own"}),
        (
            "technician",
            {
                "user_own",
                "technician_own",
                "technician_assigned",
            },
        ),
        ("manager", ALL_TICKETS),
        ("admin", ALL_TICKETS),
    ],
)
def test_role_based_ticket_visibility(
    ticket_database,
    role,
    expected,
):
    db, users, tickets = ticket_database

    result = get_all_tickets(db, users[role])

    assert {ticket.title for ticket in result} == expected


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", {"user_own"}),
        (
            "technician",
            {
                "user_own",
                "technician_own",
                "technician_assigned",
            },
        ),
        ("manager", {"manager_own"}),
        ("admin", {"admin_own"}),
    ],
)
def test_personal_ticket_visibility(
    ticket_database,
    role,
    expected,
):
    db, users, tickets = ticket_database

    result = get_my_tickets(db, users[role])

    assert {ticket.title for ticket in result} == expected


@pytest.mark.parametrize(
    "role,ticket_name,allowed",
    [
        ("user", "user_own", True),
        ("user", "other_own", False),
        ("technician", "user_own", True),
        ("technician", "technician_own", True),
        ("technician", "other_own", False),
        ("manager", "other_own", True),
        ("admin", "other_own", True),
    ],
)
def test_individual_ticket_visibility(
    ticket_database,
    role,
    ticket_name,
    allowed,
):
    db, users, tickets = ticket_database

    ticket_id = tickets[ticket_name].id

    if allowed:
        result = get_visible_ticket_by_id(
            db, ticket_id, users[role],
        )

        assert result.id == ticket_id

    else:
        with pytest.raises(HTTPException) as exc:
            get_visible_ticket_by_id(
                db, ticket_id, users[role],
            )

        assert exc.value.status_code == 404
        assert exc.value.detail == "Ticket not found"


def test_missing_ticket(ticket_database):
    db, users, tickets = ticket_database

    with pytest.raises(HTTPException) as exc:
        get_visible_ticket_by_id(
            db, uuid4(), users["user"],
        )

    assert exc.value.status_code == 404


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", (1, 0, 0, 0)),
        ("technician", (1, 1, 0, 0)),
        ("manager", (0, 0, 1, 0)),
        ("admin", (0, 0, 0, 1)),
    ],
)
def test_personal_dashboard_scope(
    ticket_database,
    role,
    expected,
):
    db, users, tickets = ticket_database

    dashboard = get_dashboard_summary(
        db, users[role],
    )

    assert (
        dashboard.assigned,
        dashboard.in_progress,
        dashboard.resolved,
        dashboard.closed,
    ) == expected
