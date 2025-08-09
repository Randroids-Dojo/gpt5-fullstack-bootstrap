from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.deps.auth import get_current_user, CurrentUser
from app.db.session import get_db_session
from app.schemas.user import UserOut, UserUpdate
from app.services.user_service import upsert_user_from_claims, update_user

router = APIRouter(prefix="/api", tags=["users"])


@router.get("/me", response_model=UserOut)
async def get_me(
    current: CurrentUser = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
):
    user = await upsert_user_from_claims(session, current.sub, current.email, current.name)
    return user


@router.put("/me", response_model=UserOut)
async def update_me(
    payload: UserUpdate,
    current: CurrentUser = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
):
    user = await update_user(session, current.user_id, payload.display_name)
    return user
