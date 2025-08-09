from __future__ import annotations

import time
from typing import Any, Dict, Optional
import httpx
from authlib.jose import jwt, JsonWebKey, JoseError
from cachetools import TTLCache

from app.config import settings

_jwks_cache: TTLCache[str, Dict[str, Any]] = TTLCache(maxsize=8, ttl=3600)


async def fetch_jwks(issuer: str) -> Dict[str, Any]:
    if issuer in _jwks_cache:
        return _jwks_cache[issuer]
    url = issuer.rstrip('/') + '/.well-known/jwks.json'
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        jwks = resp.json()
        _jwks_cache[issuer] = jwks
        return jwks


class TokenError(Exception):
    pass


async def verify_jwt(token: str) -> Dict[str, Any]:
    if not settings.auth_issuer or not settings.auth_audience:
        raise TokenError("Server auth not configured")

    jwks = await fetch_jwks(settings.auth_issuer)
    key_set = JsonWebKey.import_key_set(jwks)
    try:
        claims = jwt.decode(token, key_set)
    except JoseError as e:
        raise TokenError(f"Invalid token: {e}")

    # Validate required claims
    try:
        claims.validate_exp(leeway=30)
        claims.validate_nbf(leeway=30)
        aud = claims.get('aud')
        if isinstance(aud, list):
            if settings.auth_audience not in aud:
                raise TokenError("Invalid audience")
        else:
            if aud != settings.auth_audience:
                raise TokenError("Invalid audience")
        iss = claims.get('iss')
        if not iss or not iss.rstrip('/') == settings.auth_issuer.rstrip('/'):
            raise TokenError("Invalid issuer")
    except JoseError as e:
        raise TokenError(f"Token validation error: {e}")

    return dict(claims)
