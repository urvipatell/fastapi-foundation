from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.role import RoleService
from app.schemas.role import RoleCreateUpdate, RoleResponse, RoleListRequest, RoleListResponse
from app.utils.response import SuccessResponse, ErrorResponse
from fastapi_utils.cbv import cbv
from app.utils.constant import ROLE_CREATE_SUCCESS,ROLE_ALREADY_EXISTS, ROLE_RETRIEVE_SUCCESS, ROLE_UPDATE_SUCCESS, ROLE_DELETE_SUCCESS, ROLE_NOT_FOUND, UNEXPECTED_ERROR
from uuid import UUID

router = APIRouter()

@cbv(router)
class Role:
    db : Session = Depends(get_db)

    def __init__(self):
        self.role_service = RoleService(self.db)

    @router.post("/")
    async def create_role(self,payload: RoleCreateUpdate):
        try:
            new_role = self.role_service.create_role(payload.dict())
            if not new_role:
                return ErrorResponse.response(409, ROLE_ALREADY_EXISTS)
            return SuccessResponse.response(201, ROLE_CREATE_SUCCESS, RoleResponse.model_validate(new_role))
        except Exception as e:
            self.db.rollback()
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))

    @router.get("/{role_id}")
    async def get_role(self, role_id: str):
        try:
            role = self.role_service.get_role(role_id)
            if not role:
                return ErrorResponse.response(404, ROLE_NOT_FOUND)
            return SuccessResponse.response(200, ROLE_RETRIEVE_SUCCESS, RoleResponse.model_validate(role))
        except Exception as e:
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))

    @router.put("/{role_id}") 
    async def update_role(self, role_id: str, payload: RoleCreateUpdate):
        try:
            role = self.role_service.update_role(role_id, payload)
            if not role:
                return ErrorResponse.response(404, ROLE_NOT_FOUND)
            return SuccessResponse.response(200, ROLE_UPDATE_SUCCESS, RoleResponse.model_validate(role))
        except Exception as e:
            self.db.rollback()
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))

    @router.delete("/{role_id}")
    async def delete_role(self, role_id: UUID):
        try:
            role = self.role_service.delete_role(role_id)
            if not role:
                return ErrorResponse.response(404, ROLE_NOT_FOUND)
            return SuccessResponse.response(200, ROLE_DELETE_SUCCESS, data=None)
        except Exception as e:
            self.db.rollback()
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))

    @router.post("/list")
    async def list_roles(self, payload:RoleListRequest):
        try:
            roles_data, total_count = self.role_service.list_roles(payload)
            if payload.page_size > 0:
                total_pages = (total_count // payload.page_size) + (1 if total_count % payload.page_size else 0)
            else:
                total_pages = 1
            return SuccessResponse.response(
                        status_code=200,
                        message=ROLE_RETRIEVE_SUCCESS,
                        data=roles_data,
                        total_count=total_count,
                        total_pages=total_pages,
                        page_size=payload.page_size,
                        page_index=payload.page_index
                    )
        except Exception as e:
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))