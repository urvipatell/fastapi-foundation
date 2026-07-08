from fastapi import APIRouter, Depends
from uuid import UUID
from app.models.user import User
from sqlalchemy.orm import Session
from app.schemas.user import UserCreateUpdate, UserResponse, UserListRequest, UserListResponse ,LoginRequest
from app.core.database import get_db
from app.utils.response import SuccessResponse, ErrorResponse
from fastapi_utils.cbv import cbv
from app.services.user import UserService
from app.utils.constant import UNEXPECTED_ERROR, USER_NOT_FOUND,USER_ALREADY_EXISTS, USER_CREATE_SUCCESS, USER_RETRIEVE_SUCCESS, USER_UPDATE_SUCCESS, USER_DELETE_SUCCESS
from app.utils.logger import logger

router = APIRouter()

@cbv(router)
class User:
    db : Session = Depends(get_db)

    def __init__(self):
        self.user_service = UserService(self.db)

    @router.post("/login")
    async def login(self, payload: LoginRequest):
        try:
            logger.info(f"Login endpoint called for email: {payload.email}", extra={"source": "user_router", "action": "login_endpoint", "email": payload.email})
            
            login = self.user_service.login(payload)
            if not login:
                logger.warning(f"Login endpoint - user not found: {payload.email}", extra={"source": "user_router", "action": "login_endpoint_failed", "email": payload.email})
                return ErrorResponse.response(200, USER_NOT_FOUND)
            
            logger.info(f"Login endpoint successful for: {payload.email}", extra={"source": "user_router", "action": "login_endpoint_success", "email": payload.email, "user_id": str(login.id)})
            return SuccessResponse.response(200, USER_RETRIEVE_SUCCESS, UserResponse.model_validate(login))
        except Exception as e:
            logger.error(f"Login endpoint error for {payload.email}: {str(e)}", extra={"source": "user_router", "action": "login_endpoint_error", "email": payload.email}, exc_info=True)
            self.db.rollback()
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))


    @router.post("/")
    async def create_user(self, user: UserCreateUpdate):
        try:
            new_user = self.user_service.create_user(user.dict())
            if not new_user:
                return ErrorResponse.response(409, USER_ALREADY_EXISTS)
            return SuccessResponse.response(201, USER_CREATE_SUCCESS, UserResponse.model_validate(new_user))
        except Exception as e:
            self.db.rollback()
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))
        
    @router.put("/{user_id}")
    async def update_user(self, user_id: UUID, payload: UserCreateUpdate):
        try:
            user = self.user_service.update_user(user_id, payload.dict())
            if not user:
                return ErrorResponse.response(404, USER_NOT_FOUND)
            return SuccessResponse.response(200, USER_UPDATE_SUCCESS, UserResponse.model_validate(user))
        except Exception as e:
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))
        
    @router.get("/{user_id}")
    async def get_user(self, user_id: UUID):
        try:
            user = self.user_service.get_user(user_id)
            if not user:
                return ErrorResponse.response(404, USER_NOT_FOUND)
            return SuccessResponse.response(200, USER_RETRIEVE_SUCCESS, UserResponse.model_validate(user))
        except Exception as e:
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))
        
    @router.delete("/{user_id}")
    async def delete_user(self, user_id: UUID):
        try:
            user = self.user_service.delete_user(user_id)
            if not user:   
                return ErrorResponse.response(404, USER_NOT_FOUND)    
            return SuccessResponse.response(200, USER_DELETE_SUCCESS)
        except Exception as e:
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))
    
    @router.post("/list")
    async def list_users(self, payload: UserListRequest):
        try:
            users_list, total_count = self.user_service.list_users(payload)
            if payload.page_size > 0:
                total_pages = (total_count // payload.page_size) + (1 if total_count % payload.page_size else 0)
            else:
                total_pages = 1
            return SuccessResponse.response(
                        status_code=200, 
                        message=USER_RETRIEVE_SUCCESS, 
                        data=users_list,
                        total_count=total_count,
                        total_pages=total_pages,
                        page_size=payload.page_size,
                        page_index=payload.page_index)

        except Exception as e:
            return ErrorResponse.response(500, UNEXPECTED_ERROR.format(error_details=str(e)))   