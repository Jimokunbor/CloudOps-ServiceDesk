from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

from app.core.status import TicketStatus


TicketPriority = Literal["Low", "Medium", "High", "Critical"]


class TicketInput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=10000)
    priority: TicketPriority

    @field_validator("title", "description")
    @classmethod
    def validate_text(cls, value: str) -> str:
        if chr(0) in value:
            raise ValueError("Invalid text content")

        try:
            value.encode("utf-8")
        except UnicodeEncodeError:
            raise ValueError("Invalid text content") from None

        return value

    @field_validator("priority", mode="before")
    @classmethod
    def normalize_priority(cls, value):
        if isinstance(value, str):
            return value.strip().capitalize()

        return value


class TicketCreate(TicketInput):
    priority: TicketPriority = "Medium"


class TicketUpdate(TicketInput):
    pass


class TicketAssign(BaseModel):
    model_config = ConfigDict(extra="forbid")

    technician_id: UUID


class TicketStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: TicketStatus


class TicketDashboard(BaseModel):
    assigned: int
    in_progress: int
    resolved: int
    closed: int


class TicketResponse(BaseModel):
    id: UUID
    title: str
    description: str
    status: TicketStatus
    priority: str
    created_by: UUID
    assigned_to: UUID | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TicketDeletionResponse(BaseModel):
    message: str
