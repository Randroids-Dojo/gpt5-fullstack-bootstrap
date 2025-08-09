from __future__ import annotations

from fastapi import Depends, Header, HTTPException, status
from typing import Optional
import uuid

from app.auth.jwt import verify_jwt, TokenError


class CurrentUser:
    def __init__(self, sub: str, email: Optional[str], name: Optional[str]):
        self.sub = sub
        self.email = email
        self.name = name

    @property
    def user_id(self) -> uuid.UUID:
        try:
            return uuid.UUID(self.sub)
        except Exception:
            return uuid.uuid5(uuid.NAMESPACE_URL, self.sub)


async def get_current_user(authorization: Optional[str] = Header(None)) -> CurrentUser:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    token = authorization.split(" ", 1)[1]
    try:
        claims = await verify_jwt(token)
    except TokenError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))

    sub = str(claims.get("sub"))
    email = claims.get("email")
    name = claims.get("name") or claims.get("preferred_username")
    if not sub:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token: no sub")
    return CurrentUser(sub=sub, email=email, name=name)
