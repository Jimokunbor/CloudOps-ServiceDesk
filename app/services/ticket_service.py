from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.core.roles import UserRole
from app.core.status import TicketStatus
from app.core.ticket_authorization import (
    TicketScope,
    can_assign_ticket,
    can_change_ticket_status,
    can_create_ticket,
    can_delete_ticket,
    can_edit_ticket,
    get_ticket_scope,
    is_eligible_technician,
)
from app.models.ticket import Ticket
from app.models.user import User
from app.schemas.ticket import (
    TicketAssign,
    TicketCreate,
    TicketDashboard,
    TicketStatusUpdate,
    TicketUpdate,
)


def create_ticket(
    db: Session,
    ticket: TicketCreate,
    current_user: User,
):
    if not can_create_ticket(current_user):
        raise HTTPException(
            status_code=403,
            detail="Permission denied",
        )

    db_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status=TicketStatus.NEW,
        created_by=current_user.id,
    )

    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)

    return db_ticket


def get_visible_ticket_query(
    db: Session,
    current_user: User,
):
    scope = get_ticket_scope(current_user)
    query = db.query(Ticket)

    if scope == TicketScope.ALL:
        return query

    if scope == TicketScope.OWN:
        return query.filter(
            Ticket.created_by == current_user.id
        )

    if scope == TicketScope.OWN_OR_ASSIGNED:
        return query.filter(
            or_(
                Ticket.created_by == current_user.id,
                Ticket.assigned_to == current_user.id,
            )
        )

    raise HTTPException(
        status_code=403,
        detail="You do not have permission to access tickets.",
    )


def get_all_tickets(
    db: Session,
    current_user: User,
):
    return get_visible_ticket_query(
        db,
        current_user,
    ).all()


def get_my_tickets(
    db: Session,
    current_user: User,
):
    query = get_visible_ticket_query(
        db,
        current_user,
    )

    return query.filter(
        or_(
            Ticket.created_by == current_user.id,
            Ticket.assigned_to == current_user.id,
        )
    ).all()


def get_visible_ticket_by_id(
    db: Session,
    ticket_id: UUID,
    current_user: User,
):
    ticket = (
        get_visible_ticket_query(
            db,
            current_user,
        )
        .filter(Ticket.id == ticket_id)
        .first()
    )

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found",
        )

    return ticket


def get_ticket_by_id(
    db: Session,
    ticket_id: UUID,
):
    return (
        db.query(Ticket)
        .filter(Ticket.id == ticket_id)
        .first()
    )


def delete_ticket(
    db: Session,
    ticket_id: UUID,
    current_user: User,
):
    if not can_delete_ticket(current_user):
        raise HTTPException(
            status_code=403,
            detail="Permission denied",
        )

    ticket = get_visible_ticket_by_id(
        db, ticket_id, current_user,
    )

    db.delete(ticket)
    db.commit()

    return ticket


def update_ticket(
    db: Session,
    ticket_id: UUID,
    ticket_data: TicketUpdate,
    current_user: User,
):
    ticket = get_visible_ticket_by_id(
        db, ticket_id, current_user,
    )

    if not can_edit_ticket(current_user, ticket):
        raise HTTPException(
            status_code=403,
            detail="Permission denied",
        )

    ticket.title = ticket_data.title
    ticket.description = ticket_data.description
    ticket.priority = ticket_data.priority

    db.commit()
    db.refresh(ticket)

    return ticket


def assign_ticket(
    db: Session,
    ticket_id: UUID,
    assignment: TicketAssign,
    current_user: User,
):
    if not can_assign_ticket(current_user):
        raise HTTPException(
            status_code=403,
            detail="Permission denied",
        )

    ticket = get_visible_ticket_by_id(
        db, ticket_id, current_user,
    )

    if ticket.status not in {
        TicketStatus.NEW,
        TicketStatus.ASSIGNED,
        TicketStatus.IN_PROGRESS,
    }:
        raise HTTPException(
            status_code=400,
            detail="Ticket cannot be assigned in its current state",
        )

    technician = (
        db.query(User)
        .filter(User.id == assignment.technician_id)
        .first()
    )

    if technician is None:
        raise HTTPException(
            status_code=404,
            detail="Technician not found",
        )

    if not is_eligible_technician(technician):
        raise HTTPException(
            status_code=400,
            detail="Assignee must be an active technician",
        )

    ticket.assigned_to = technician.id

    if ticket.status == TicketStatus.NEW:
        ticket.status = TicketStatus.ASSIGNED

    db.commit()
    db.refresh(ticket)

    return ticket


def update_ticket_status(
    db: Session,
    ticket_id: UUID,
    status_update: TicketStatusUpdate,
    current_user: User,
):
    ticket = get_visible_ticket_by_id(
        db, ticket_id, current_user,
    )

    if not can_change_ticket_status(
        current_user,
        ticket,
    ):
        raise HTTPException(
            status_code=403,
            detail="Permission denied",
        )

    allowed_transitions = {
        TicketStatus.NEW: [],
        TicketStatus.ASSIGNED: [
            TicketStatus.IN_PROGRESS,
        ],
        TicketStatus.IN_PROGRESS: [
            TicketStatus.RESOLVED,
        ],
        TicketStatus.RESOLVED: [
            TicketStatus.CLOSED,
        ],
        TicketStatus.CLOSED: [],
    }

    current_status = ticket.status
    new_status = status_update.status

    if ticket.assigned_to is None:
        raise HTTPException(
            status_code=400,
            detail="Ticket must be assigned first",
        )

    if new_status not in allowed_transitions.get(
        current_status,
        [],
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket status transition",
        )

    ticket.status = new_status

    db.commit()
    db.refresh(ticket)

    return ticket


def get_dashboard_summary(
    db: Session,
    current_user: User,
) -> TicketDashboard:
    tickets = get_my_tickets(
        db=db,
        current_user=current_user,
    )

    return TicketDashboard(
        assigned=sum(
            ticket.status == TicketStatus.ASSIGNED
            for ticket in tickets
        ),
        in_progress=sum(
            ticket.status == TicketStatus.IN_PROGRESS
            for ticket in tickets
        ),
        resolved=sum(
            ticket.status == TicketStatus.RESOLVED
            for ticket in tickets
        ),
        closed=sum(
            ticket.status == TicketStatus.CLOSED
            for ticket in tickets
        ),
    )