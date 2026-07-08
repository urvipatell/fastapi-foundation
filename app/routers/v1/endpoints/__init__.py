from fastapi import APIRouter
from app.routers.v1.endpoints import role, user

router = APIRouter()

router.include_router(user.router, prefix="/users", tags=["users"])
router.include_router(role.router, prefix="/roles", tags=["roles"])