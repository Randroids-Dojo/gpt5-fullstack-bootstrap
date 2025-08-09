from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.deps.auth import get_current_user  # noqa: F401 force auth
from app.db.session import get_db_session
from app.schemas.global_state import CounterOut
from app.services.counter_service import get_counter, increment_counter

router = APIRouter(prefix="/api/counter", tags=["counter"])


@router.get("", response_model=CounterOut)
async def read_counter(
    session: AsyncSession = Depends(get_db_session),
    _: None = Depends(get_current_user),
):
    value = await get_counter(session)
    return CounterOut(value=value)


@router.post("/increment", response_model=CounterOut)
async def increment(
    session: AsyncSession = Depends(get_db_session),
    _: None = Depends(get_current_user),
):
    value = await increment_counter(session)
    return CounterOut(value=value)
