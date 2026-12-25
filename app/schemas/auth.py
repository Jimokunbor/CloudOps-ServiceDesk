from typing import Annotated

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    SecretStr,
    StringConstraints,
    field_validator,
)


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None


class LoginRequest(BaseModel):
    email: str
    password: str


class UserCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        hide_input_in_errors=True,
    )

    full_name: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=100,
        ),
    ]

    email: EmailStr = Field(max_length=255)

    password: SecretStr = Field(
        min_length=15,
        max_length=72,
    )

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value: str) -> str:
        if chr(0) in value:
            raise ValueError("Invalid full name")
        return value

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: SecretStr) -> SecretStr:
        password = value.get_secret_value()

        if chr(0) in password or not password.strip():
            raise ValueError("Invalid password")

        try:
            password_bytes = password.encode("utf-8")
        except UnicodeEncodeError:
            raise ValueError("Invalid password") from None

        if len(password_bytes) > 72:
            raise ValueError("Password exceeds supported byte length")

        return value
