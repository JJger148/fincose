"""API Dependencies."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.core.security import decode_token, Role, check_permission, Permission

security = HTTPBearer()


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
) -> dict:
    """Get current authenticated user from JWT token."""
    token = credentials.credentials
    payload = decode_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    return {
        "user_id": payload.get("sub"),
        "role": payload.get("role", "accountant"),
        "email": payload.get("email"),
    }


def require_permission(permission: Permission):
    """Dependency to require a specific permission."""
    async def permission_checker(
        current_user: Annotated[dict, Depends(get_current_user)],
    ) -> dict:
        role = Role(current_user.get("role", "accountant"))
        if not check_permission(role, permission):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permission denied: {permission.value}",
            )
        return current_user

    return permission_checker
