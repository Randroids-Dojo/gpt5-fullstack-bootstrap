from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import exc as orm_exc
from app.models.global_state import GlobalState
from app.db.redis_client import get_redis

CACHE_KEY = "global_counter"
CACHE_TTL_SECONDS = 5


async def get_counter(session: AsyncSession) -> int:
    redis = get_redis()
    cached = await redis.get(CACHE_KEY)
    if cached is not None:
        try:
            return int(cached)
        except ValueError:
            pass
    result = await session.execute(select(GlobalState).where(GlobalState.id == 1))
    state = result.scalar_one_or_none()
    value = state.counter if state else 0
    await redis.set(CACHE_KEY, value, ex=CACHE_TTL_SECONDS)
    return value


async def increment_counter(session: AsyncSession) -> int:
    # acquire row with FOR UPDATE to avoid race
    result = await session.execute(select(GlobalState).where(GlobalState.id == 1).with_for_update())
    state = result.scalar_one_or_none()
    if state is None:
        state = GlobalState(id=1, counter=0)
        session.add(state)
        await session.flush()
    state.counter += 1
    await session.commit()
    # invalidate cache
    redis = get_redis()
    await redis.delete(CACHE_KEY)
    return state.counter
