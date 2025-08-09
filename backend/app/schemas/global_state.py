from __future__ import annotations

from pydantic import BaseModel


class CounterOut(BaseModel):
    value: int
