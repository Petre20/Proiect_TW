from datetime import datetime
from typing import Annotated, Literal

from pydantic import AfterValidator, BaseModel, ConfigDict, EmailStr, Field, SecretStr, computed_field, field_validator

from app.services.avatar import avatar_version


def normalize_display_name(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("Numele este obligatoriu.")
    return value


DisplayName = Annotated[str, Field(min_length=1, max_length=100), AfterValidator(normalize_display_name)]


class AuthInput(BaseModel):
    model_config = ConfigDict(extra="forbid")


class EmailInput(AuthInput):
    email: EmailStr = Field(max_length=255)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()


class RegisterInput(EmailInput):
    name: DisplayName
    password: SecretStr = Field(min_length=8, max_length=128)


class LoginInput(EmailInput):
    password: SecretStr = Field(min_length=1, max_length=128)


class VerifyEmailInput(AuthInput):
    token: SecretStr = Field(min_length=20, max_length=512)


class UserOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: Literal["user", "admin"]
    is_active: bool
    email_verified: bool
    interests: list[str]
    created_at: datetime
    avatar_key: str | None = Field(default=None, exclude=True)

    @computed_field
    @property
    def avatar_url(self) -> str | None:
        if self.avatar_key is None:
            return None
        return f"/api/users/me/avatar?v={avatar_version(self.avatar_key)}"


class MessageOutput(BaseModel):
    message: str
