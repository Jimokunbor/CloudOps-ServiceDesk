from uuid import UUID

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_db as get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.ticket import (
    TicketAssign,
    TicketCreate,
    TicketDashboard,
    TicketDeletionResponse,
    TicketResponse,
    TicketStatusUpdate,
    TicketUpdate,
)
from app.services.ticket_service import (
    assign_ticket,
    create_ticket,
    delete_ticket,
    get_all_tickets,
    get_dashboard_summary,
    get_my_tickets,
    get_visible_ticket_by_id,
    update_ticket,
    update_ticket_status,
)

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
    dependencies=[Depends(get_current_user)],
)


@router.post("/", response_model=TicketResponse)
def create_new_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_ticket(
        db=db,
        ticket=ticket,
        current_user=current_user,
    )


@router.get("/", response_model=list[TicketResponse])
def read_all_tickets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_all_tickets(
        db=db,
        current_user=current_user,
    )


@router.get("/my", response_model=list[TicketResponse])
def read_my_tickets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_my_tickets(
        db=db,
        current_user=current_user,
    )


@router.get(
    "/my/dashboard",
    response_model=TicketDashboard,
)
def read_dashboard_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_dashboard_summary(
        db=db,
        current_user=current_user,
    )


@router.get("/{ticket_id}", response_model=TicketResponse)
def read_ticket(
    ticket_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_visible_ticket_by_id(
        db=db,
        ticket_id=ticket_id,
        current_user=current_user,
    )


@router.put("/{ticket_id}", response_model=TicketResponse)
def edit_ticket(
    ticket_id: UUID,
    ticket: TicketUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return update_ticket(
        db=db,
        ticket_id=ticket_id,
        ticket_data=ticket,
        current_user=current_user,
    )


@router.post(
    "/{ticket_id}/assign",
    response_model=TicketResponse,
)
def assign_ticket_to_technician(
    ticket_id: UUID,
    assignment: TicketAssign,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return assign_ticket(
        db=db,
        ticket_id=ticket_id,
        assignment=assignment,
        current_user=current_user,
    )


@router.patch(
    "/{ticket_id}/status",
    response_model=TicketResponse,
)
def change_ticket_status(
    ticket_id: UUID,
    status_update: TicketStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return update_ticket_status(
        db=db,
        ticket_id=ticket_id,
        status_update=status_update,
        current_user=current_user,
    )


@router.delete("/{ticket_id}", response_model=TicketDeletionResponse)
def remove_ticket(
    ticket_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    delete_ticket(
        db=db,
        ticket_id=ticket_id,
        current_user=current_user,
    )

    return {
        "message": "Ticket deleted successfully"
    }
