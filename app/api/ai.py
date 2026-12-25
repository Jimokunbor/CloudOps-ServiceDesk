from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from app.api.dependencies import get_current_user
from app.core.ticket_authorization import can_access_ai
from app.models.user import User

from app.ai.prompts import build_ticket_prompt
from app.ai.schemas import AITicketRequest
from app.ai.service import AIService

def require_ai_access(
    current_user: User = Depends(get_current_user),
) -> User:
    if not can_access_ai(current_user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Permission denied",
        )

    return current_user


router = APIRouter(
    prefix="/ai",
    tags=["Artificial Intelligence"],
    dependencies=[Depends(require_ai_access)],
)

ai_service = AIService()


@router.post("/classify")
def classify_ticket(
    request: AITicketRequest,
):
    prompt = build_ticket_prompt(
        title=request.title,
        description=request.description,
    )

    result = ai_service.generate(prompt)

    return result


@router.post("/summarize")
def summarize_ticket(
    request: AITicketRequest,
):
    prompt = f"""
Summarize the following IT support ticket.

Title:
{request.title}

Description:
{request.description}
"""

    result = ai_service.generate(prompt)

    return result


@router.post("/priority")
def recommend_priority(
    request: AITicketRequest,
):
    prompt = f"""
Determine the priority of this IT support ticket.

Title:
{request.title}

Description:
{request.description}

Respond with:

Priority:
Reason:
"""

    result = ai_service.generate(prompt)

    return result