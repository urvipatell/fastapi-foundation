from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import Optional

class RoleCreateUpdate(BaseModel):
    name: str

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }

class RoleResponse(BaseModel):
    id: UUID
    name: str
    is_active: bool
    is_deleted: bool
    created_at: datetime

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }

class RoleListRequest(BaseModel):
    page_index: int = 1
    page_size: int = 10
    order_by: Optional[str] = "created_at"
    order: str = "asc"
    search: str = None
    created_at: datetime = None

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }

class RoleListResponse(BaseModel):
    roles: list[RoleResponse]

    model_config = {
        "from_attributes": True,
        "form_attributes": True,
    }