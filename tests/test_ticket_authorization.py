from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.core.roles import UserRole
from app.core.status import TicketStatus
from app.core.ticket_authorization import (
    TicketScope,
    can_access_ai,
    can_assign_ticket,
    can_change_ticket_status,
    can_create_ticket,
    can_delete_ticket,
    can_edit_ticket,
    can_read_ticket,
    get_ticket_scope,
    is_eligible_technician,
)


def make_user(role, active=True):
    return SimpleNamespace(
        id=uuid4(),
        role=role,
        is_active=active,
    )


@pytest.mark.parametrize(
    "role,scope,assign,delete,ai",
    [
        (UserRole.USER, TicketScope.OWN, False, False, False),
        (
            UserRole.TECHNICIAN,
            TicketScope.OWN_OR_ASSIGNED,
            False, False, True,
        ),
        (UserRole.MANAGER, TicketScope.ALL, True, False, True),
        (UserRole.ADMIN, TicketScope.ALL, True, True, True),
    ],
)
def test_role_permissions(role, scope, assign, delete, ai):
    user = make_user(role)

    assert get_ticket_scope(user) == scope
    assert can_create_ticket(user) is True
    assert can_assign_ticket(user) is assign
    assert can_delete_ticket(user) is delete
    assert can_access_ai(user) is ai

    assert is_eligible_technician(user) is (
        role == UserRole.TECHNICIAN
    )


@pytest.mark.parametrize(
    "role,owns,assigned,ticket_status,read,edit,change",
    [
        (
            UserRole.USER, True, False,
            TicketStatus.NEW, True, True, False,
        ),
        (
            UserRole.USER, True, False,
            TicketStatus.ASSIGNED, True, False, False,
        ),
        (
            UserRole.USER, False, False,
            TicketStatus.NEW, False, False, False,
        ),
        (
            UserRole.USER, False, True,
            TicketStatus.ASSIGNED, False, False, False,
        ),
        (
            UserRole.TECHNICIAN, False, True,
            TicketStatus.ASSIGNED, True, True, True,
        ),
        (
            UserRole.TECHNICIAN, False, False,
            TicketStatus.ASSIGNED, False, False, False,
        ),
        (
            UserRole.TECHNICIAN, True, False,
            TicketStatus.NEW, True, True, False,
        ),
        (
            UserRole.TECHNICIAN, True, False,
            TicketStatus.IN_PROGRESS, True, False, False,
        ),
        (
            UserRole.MANAGER, False, False,
            TicketStatus.ASSIGNED, True, True, True,
        ),
        (
            UserRole.ADMIN, False, False,
            TicketStatus.ASSIGNED, True, True, True,
        ),
    ],
)
def test_resource_permissions(
    role,
    owns,
    assigned,
    ticket_status,
    read,
    edit,
    change,
):
    user = make_user(role)

    ticket = SimpleNamespace(
        id=uuid4(),
        created_by=user.id if owns else uuid4(),
        assigned_to=user.id if assigned else uuid4(),
        status=ticket_status,
    )

    assert can_read_ticket(user, ticket) is read
    assert can_edit_ticket(user, ticket) is edit
    assert can_change_ticket_status(user, ticket) is change


@pytest.mark.parametrize(
    "role",
    list(UserRole) + ["unknown"],
)
@pytest.mark.parametrize("active", [False, None])
def test_inactive_accounts_are_denied(role, active):
    user = make_user(role, active)

    ticket = SimpleNamespace(
        created_by=user.id,
        assigned_to=user.id,
        status=TicketStatus.NEW,
    )

    assert get_ticket_scope(user) == TicketScope.NONE
    assert not can_create_ticket(user)
    assert not can_read_ticket(user, ticket)
    assert not can_edit_ticket(user, ticket)
    assert not can_assign_ticket(user)
    assert not can_delete_ticket(user)
    assert not can_change_ticket_status(user, ticket)
    assert not can_access_ai(user)
    assert not is_eligible_technician(user)


def test_unknown_active_role_is_denied():
    user = make_user("unknown")

    ticket = SimpleNamespace(
        created_by=user.id,
        assigned_to=user.id,
        status=TicketStatus.NEW,
    )

    assert get_ticket_scope(user) == TicketScope.NONE
    assert not can_create_ticket(user)
    assert not can_read_ticket(user, ticket)
    assert not can_edit_ticket(user, ticket)
    assert not can_assign_ticket(user)
    assert not can_delete_ticket(user)
    assert not can_change_ticket_status(user, ticket)
    assert not can_access_ai(user)
