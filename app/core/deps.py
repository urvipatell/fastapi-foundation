"""FastAPI dependencies for authentication & authorization.

The JWTAuthMiddleware already verifies the access token on every non-public
request and stashes the claims on `request.state.current_user`. These helpers
read that state for routes:

  * get_current_user  -> the claims dict (401 if somehow absent)
  * require_roles(...) -> guard a route to specific org_role values (403 otherwise)

Example:
    @router.post("/admin/orgs/{id}/approve")
    async def approve(id, user: dict = Depends(require_roles("SUPER_ADMIN"))):
        ...
"""

from fastapi import Depends, HTTPException, Request, status


def get_current_user(request: Request) -> dict:
    """Return the JWT claims the middleware placed on the request."""
    user = getattr(request.state, "current_user", None)
    if not user:
        # Reached only if a route outside the middleware's reach is hit, or the
        # path was (mis)configured as public. Fail closed.
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
        )
    return user


def require_roles(*allowed_roles: str):
    """Dependency factory: only let through users whose `role` is in allowed_roles."""

    def checker(user: dict = Depends(get_current_user)) -> dict:
        if user.get("role") not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return user

    return checker
