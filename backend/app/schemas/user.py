from __future__ import annotations

from pydantic import BaseModel
import uuid


class UserOut(BaseModel):
    id: uuid.UUID
    email: str | None = None
    display_name: str | None = None

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    display_name: str | None = None
