from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING

from app.core.roles import UserRole
from app.core.status import TicketStatus

if TYPE_CHECKING:
    from app.models.ticket import Ticket
    from app.models.user import User


class TicketScope(str, Enum):
    NONE = "none"
    OWN = "own"
    OWN_OR_ASSIGNED = "own_or_assigned"
    ALL = "all"


MANAGEMENT_ROLES = frozenset({
    UserRole.MANAGER,
    UserRole.ADMIN,
})

AI_SUPPORT_ROLES = frozenset({
    UserRole.TECHNICIAN,
    UserRole.MANAGER,
    UserRole.ADMIN,
})


def is_active_user(user: User) -> bool:
    return (
        user is not None
        and user.id is not None
        and user.is_active is True
    )


def get_ticket_scope(user: User) -> TicketScope:
    if not is_active_user(user):
        return TicketScope.NONE

    if user.role in MANAGEMENT_ROLES:
        return TicketScope.ALL

    if user.role == UserRole.TECHNICIAN:
        return TicketScope.OWN_OR_ASSIGNED

    if user.role == UserRole.USER:
        return TicketScope.OWN

    return TicketScope.NONE


def can_create_ticket(user: User) -> bool:
    return get_ticket_scope(user) != TicketScope.NONE


def can_read_ticket(
    user: User,
    ticket: Ticket,
) -> bool:
    scope = get_ticket_scope(user)

    if scope == TicketScope.ALL:
        return True

    if scope == TicketScope.OWN:
        return ticket.created_by == user.id

    if scope == TicketScope.OWN_OR_ASSIGNED:
        return (
            ticket.created_by == user.id
            or ticket.assigned_to == user.id
        )

    return False


def can_edit_ticket(
    user: User,
    ticket: Ticket,
) -> bool:
    scope = get_ticket_scope(user)

    if scope == TicketScope.ALL:
        return True

    if scope == TicketScope.NONE:
        return False

    if (
        ticket.created_by == user.id
        and ticket.status == TicketStatus.NEW
    ):
        return True

    return (
        scope == TicketScope.OWN_OR_ASSIGNED
        and ticket.assigned_to == user.id
    )


def can_assign_ticket(user: User) -> bool:
    return (
        is_active_user(user)
        and user.role in MANAGEMENT_ROLES
    )


def is_eligible_technician(user: User) -> bool:
    return (
        is_active_user(user)
        and user.role == UserRole.TECHNICIAN
    )


def can_change_ticket_status(
    user: User,
    ticket: Ticket,
) -> bool:
    if not is_active_user(user):
        return False

    if user.role in MANAGEMENT_ROLES:
        return True

    return (
        user.role == UserRole.TECHNICIAN
        and ticket.assigned_to == user.id
    )


def can_delete_ticket(user: User) -> bool:
    return (
        is_active_user(user)
        and user.role == UserRole.ADMIN
    )


def can_access_ai(user: User) -> bool:
    return (
        is_active_user(user)
        and user.role in AI_SUPPORT_ROLES
    )
