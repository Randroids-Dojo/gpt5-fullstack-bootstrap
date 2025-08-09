from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
import uuid


async def upsert_user_from_claims(session: AsyncSession, sub: str, email: str | None, name: str | None) -> User:
    # sub is expected to be a UUID-like string; if not, generate UUID5
    try:
        user_id = uuid.UUID(sub)
    except Exception:
        user_id = uuid.uuid5(uuid.NAMESPACE_URL, sub)

    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if user is None:
        user = User(id=user_id, email=email, display_name=name)
        session.add(user)
    else:
        # do not overwrite email/display_name if None
        if email and user.email != email:
            user.email = email
        if name and user.display_name != name:
            user.display_name = name
    await session.commit()
    await session.refresh(user)
    return user


async def update_user(session: AsyncSession, user_id: uuid.UUID, display_name: str | None) -> User:
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one()
    user.display_name = display_name
    await session.commit()
    await session.refresh(user)
    return user
