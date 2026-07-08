from datetime import datetime
from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from app.schemas.role import RoleResponse

class LoginRequest(BaseModel):
    email : str
    password : str

    model_config={
        "form_attributes" :True,
        "from_attributes": True
    }

class UserCreateUpdate(BaseModel):
    name: str
    email: str
    password: str
    role_id: UUID

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }


class UserResponse(BaseModel):
    id: UUID
    name: str
    email: str
    role : RoleResponse
    is_active: bool
    is_deleted: bool
    created_at: datetime

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }

class UserListRequest(BaseModel):
    page_index: int = 1
    page_size: int = 0
    order_by: Optional[str] = "created_at"
    order: Optional[str] = "asc"
    is_active : Optional[bool] = None
    search: Optional[str] = None

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }
    

class UserListResponse(BaseModel):
    users: list[UserResponse]

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }