from pydantic import BaseModel, ConfigDict, Field


class AIRequest(BaseModel):
    prompt: str


class AIResponse(BaseModel):
    provider: str

    model: str

    response: str

    success: bool

class AITicketRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str = Field(
        min_length=1,
        max_length=200,
    )

    description: str = Field(
        min_length=1,
        max_length=10000,
    )
