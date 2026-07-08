from psycopg2 import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.role import Role
from app.models.user import User
from app.schemas.user import UserResponse
from app.core.security import hash_password,verify_password
from app.utils.logger import logger

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def login (self, payload):
        try:
            logger.info(f"Login attempt for email: {payload.email}", extra={"source": "user_service", "action": "login_attempt"})
            
            user = self.db.query(User).filter(User.email == payload.email, User.is_active == True).first()
            if not user:
                logger.warning(f"Login failed - user not found: {payload.email}", extra={"source": "user_service", "action": "login_failed", "reason": "user_not_found"})
                return None
            
            verify = verify_password(payload.password, user.hashed_password)
            if not verify:
                logger.warning(f"Login failed - invalid password: {payload.email}", extra={"source": "user_service", "action": "login_failed", "reason": "invalid_password", "user_id": str(user.id)})
                return None
            
            logger.info(f"Login successful for user: {payload.email}", extra={"source": "user_service", "action": "login_success", "user_id": str(user.id), "role": user.role.name})
            return user 
        except Exception as e:
            logger.error(f"Login error for email {payload.email}: {str(e)}", extra={"source": "user_service", "action": "login_error"}, exc_info=True)
            self.db.rollback()
            raise e
            
    def create_user(self, user_data):
        try:
            logger.info(f"Creating user with email: {user_data.get('email')}", extra={"source": "user_service", "action": "create_user_attempt"})
            
            # Hash password before storing
            if "password" in user_data:
                user_data["hashed_password"] = hash_password(user_data.pop("password"))
            
            new_user = User(**user_data)
            self.db.add(new_user)
            self.db.commit()
            self.db.refresh(new_user)
            
            logger.info(f"User created successfully: {new_user.email}", extra={"source": "user_service", "action": "create_user_success", "user_id": str(new_user.id), "user_email": new_user.email})
            return new_user
        
        except IntegrityError as e:
            self.db.rollback()
            logger.warning(f"User creation failed - integrity error (likely duplicate email): {user_data.get('email')}", extra={"source": "user_service", "action": "create_user_failed", "reason": "integrity_error"})
            return None
        
        except Exception as e:
            self.db.rollback()
            logger.error(f"User creation error for email {user_data.get('email')}: {str(e)}", extra={"source": "user_service", "action": "create_user_error"}, exc_info=True)
            raise e 
    
    def update_user(self, user_id, user_data):
        try:
            logger.info(f"Updating user: {user_id}", extra={"source": "user_service", "action": "update_user_attempt", "user_id": str(user_id)})
            
            user = self.db.query(User).filter(User.id == user_id).first()
            if not user:
                logger.warning(f"Update failed - user not found: {user_id}", extra={"source": "user_service", "action": "update_user_failed", "reason": "user_not_found", "user_id": str(user_id)})
                return None
            
            # Hash password if it's being updated
            if "password" in user_data:
                user_data["hashed_password"] = hash_password(user_data.pop("password"))
                logger.info(f"Password updated for user: {user_id}", extra={"source": "user_service", "action": "password_updated", "user_id": str(user_id)})
            
            # Log which fields are being updated
            updated_fields = list(user_data.keys())
            logger.info(f"Updating fields for user {user_id}: {updated_fields}", extra={"source": "user_service", "action": "update_fields", "user_id": str(user_id), "fields": updated_fields})
            
            for key, value in user_data.items():
                setattr(user, key, value)
            self.db.commit()
            self.db.refresh(user)
            
            logger.info(f"User updated successfully: {user_id}", extra={"source": "user_service", "action": "update_user_success", "user_id": str(user_id), "updated_fields": updated_fields})
            return user

        except IntegrityError as e:
            self.db.rollback()
            logger.warning(f"User update failed - integrity error: {user_id}", extra={"source": "user_service", "action": "update_user_failed", "reason": "integrity_error", "user_id": str(user_id)})
            return None

        except Exception as e:
            self.db.rollback()
            logger.error(f"User update error for {user_id}: {str(e)}", extra={"source": "user_service", "action": "update_user_error", "user_id": str(user_id)}, exc_info=True)
            raise e
        
    def get_user(self, user_id):
        try:
            logger.debug(f"Fetching user: {user_id}", extra={"source": "user_service", "action": "get_user", "user_id": str(user_id)})
            
            user = self.db.query(User).filter(User.id == user_id).first()
            
            if user:
                logger.debug(f"User found: {user_id}", extra={"source": "user_service", "action": "get_user_success", "user_id": str(user_id), "user_email": user.email})
            else:
                logger.warning(f"User not found: {user_id}", extra={"source": "user_service", "action": "get_user_not_found", "user_id": str(user_id)})
            
            return user
        except Exception as e:
            logger.error(f"Get user error for {user_id}: {str(e)}", extra={"source": "user_service", "action": "get_user_error", "user_id": str(user_id)}, exc_info=True)
            raise e
        
    def delete_user(self, user_id):
        try:
            logger.info(f"Deleting user (soft delete): {user_id}", extra={"source": "user_service", "action": "delete_user_attempt", "user_id": str(user_id)})
            
            user = self.get_user(user_id)
            if not user:
                logger.warning(f"Delete failed - user not found: {user_id}", extra={"source": "user_service", "action": "delete_user_failed", "reason": "user_not_found", "user_id": str(user_id)})
                return None
            
            user.is_deleted = True
            user.is_active = False
            self.db.commit()
            
            logger.info(f"User soft deleted successfully: {user_id}", extra={"source": "user_service", "action": "delete_user_success", "user_id": str(user_id), "user_email": user.email})
            return user
        except Exception as e:
            self.db.rollback()
            logger.error(f"Delete user error for {user_id}: {str(e)}", extra={"source": "user_service", "action": "delete_user_error", "user_id": str(user_id)}, exc_info=True)
            raise e
        
    def list_users(self, payload):
        try:
            logger.info(f"Listing users with filters - page: {payload.page_index}, size: {payload.page_size}, search: {payload.search}", 
                       extra={"source": "user_service", "action": "list_users", "page_index": payload.page_index, "page_size": payload.page_size, "search": payload.search})
            
            query = self.db.query(User).join(User.role).filter(User.is_deleted == False)
            
            # Search functionality
            if payload.search:
                search_term = f"%{payload.search}%"
                query = query.filter(
                    or_(User.name.ilike(search_term), 
                          User.email.ilike(search_term),
                          Role.name.ilike(search_term))
                )
                logger.debug(f"Applied search filter: {payload.search}", extra={"source": "user_service", "action": "search_applied", "search_term": payload.search})

            # Filter by is_active if provided
            if payload.is_active is not None:
                query = query.filter(User.is_active == payload.is_active)
                logger.debug(f"Applied active filter: {payload.is_active}", extra={"source": "user_service", "action": "active_filter_applied", "is_active": payload.is_active})
            
            # Ordering
            order_by_column = payload.order_by if payload.order_by else "created_at"
            # Validate column exists to prevent errors
            if not hasattr(User, order_by_column):
                logger.warning(f"Invalid order_by column '{order_by_column}', using 'created_at'", extra={"source": "user_service", "action": "invalid_order_column", "requested_column": order_by_column})
                order_by_column = "created_at"
            order_func = getattr(getattr(User, order_by_column), payload.order)()
            query = query.order_by(order_func)

            # Pagination
            total_count = query.count()
            logger.debug(f"Total users found: {total_count}", extra={"source": "user_service", "action": "count_result", "total_count": total_count})
            
            if payload.page_size > 0:
                page_index = max(payload.page_index, 1)
                results = query.offset((page_index - 1) * payload.page_size).limit(payload.page_size).all()
                logger.debug(f"Applied pagination: offset={((page_index - 1) * payload.page_size)}, limit={payload.page_size}", 
                           extra={"source": "user_service", "action": "pagination_applied"})
            else:
                results = query.all()
            
            user_list = [UserResponse.model_validate(user) for user in results]
            
            logger.info(f"Successfully listed {len(user_list)} users out of {total_count} total", 
                       extra={"source": "user_service", "action": "list_users_success", "returned_count": len(user_list), "total_count": total_count})

            return user_list, total_count
            
        except Exception as e:
            logger.error(f"List users error: {str(e)}", extra={"source": "user_service", "action": "list_users_error"}, exc_info=True)
            raise e