from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.role import Role
from app.schemas.role import RoleResponse
from app.utils.logger import logger

class RoleService:
    def __init__(self, db: Session):
        self.db = db

    def create_role(self, role_data):
        try:
            logger.info(f"Creating role: {role_data.get('name')}", extra={"source": "role_service", "action": "create_role_attempt", "role_name": role_data.get('name')})

            new_role = Role(
                name=role_data.get("name"),
                description=role_data.get("description"),
                is_active=True,
                is_deleted=False,
            )

            self.db.add(new_role)
            self.db.commit()
            self.db.refresh(new_role)
            
            logger.info(f"Role created successfully: {new_role.name}", extra={"source": "role_service", "action": "create_role_success", "role_id": str(new_role.id), "role_name": new_role.name})
            return new_role
        except IntegrityError as e:
            self.db.rollback()
            logger.warning(f"Role creation failed - integrity error (likely duplicate name): {role_data.get('name')}", extra={"source": "role_service", "action": "create_role_failed", "reason": "integrity_error", "role_name": role_data.get('name')})
            return None
        except Exception as e:
            self.db.rollback()
            logger.error(f"Role creation error for {role_data.get('name')}: {str(e)}", extra={"source": "role_service", "action": "create_role_error", "role_name": role_data.get('name')}, exc_info=True)
            raise e
        
    def get_role(self, role_id):
        try:
            logger.debug(f"Fetching role: {role_id}", extra={"source": "role_service", "action": "get_role", "role_id": str(role_id)})
            
            role = self.db.query(Role).filter(Role.id == role_id).first()
            
            if role:
                logger.debug(f"Role found: {role_id}", extra={"source": "role_service", "action": "get_role_success", "role_id": str(role_id), "role_name": role.name})
            else:
                logger.warning(f"Role not found: {role_id}", extra={"source": "role_service", "action": "get_role_not_found", "role_id": str(role_id)})
            
            return role
        except Exception as e:
            logger.error(f"Get role error for {role_id}: {str(e)}", extra={"source": "role_service", "action": "get_role_error", "role_id": str(role_id)}, exc_info=True)
            raise e
        
    def update_role(self, role_id, role_data):
        try:
            logger.info(f"Updating role: {role_id}", extra={"source": "role_service", "action": "update_role_attempt", "role_id": str(role_id)})
            
            role = self.db.query(Role).filter(Role.id == role_id).first()
            if not role:
                logger.warning(f"Update failed - role not found: {role_id}", extra={"source": "role_service", "action": "update_role_failed", "reason": "role_not_found", "role_id": str(role_id)})
                return None
            
            # Log what's being updated
            old_name = role.name
            role.name = role_data.name
            if hasattr(role_data, 'description') and role_data.description is not None:
                role.description = role_data.description
                
            self.db.commit()
            self.db.refresh(role)
            
            logger.info(f"Role updated successfully: {role_id} ('{old_name}' -> '{role.name}')", extra={"source": "role_service", "action": "update_role_success", "role_id": str(role_id), "old_name": old_name, "new_name": role.name})
            return role
        except Exception as e:
            self.db.rollback()
            logger.error(f"Update role error for {role_id}: {str(e)}", extra={"source": "role_service", "action": "update_role_error", "role_id": str(role_id)}, exc_info=True)
            raise e
        
    def delete_role(self, role_id):
        try:
            logger.info(f"Deleting role (soft delete): {role_id}", extra={"source": "role_service", "action": "delete_role_attempt", "role_id": str(role_id)})
            
            role = self.get_role(role_id)
            if not role:
                logger.warning(f"Delete failed - role not found: {role_id}", extra={"source": "role_service", "action": "delete_role_failed", "reason": "role_not_found", "role_id": str(role_id)})
                return None
            
            role.is_deleted = True
            role.is_active = False
            self.db.commit()
            
            logger.info(f"Role soft deleted successfully: {role_id}", extra={"source": "role_service", "action": "delete_role_success", "role_id": str(role_id), "role_name": role.name})
            return role
        except Exception as e:
            self.db.rollback()
            logger.error(f"Delete role error for {role_id}: {str(e)}", extra={"source": "role_service", "action": "delete_role_error", "role_id": str(role_id)}, exc_info=True)
            raise e
    
    def list_roles(self, payload):
        try:
            logger.info(f"Listing roles with filters - page: {payload.page_index}, size: {payload.page_size}, search: {payload.search}", 
                       extra={"source": "role_service", "action": "list_roles", "page_index": payload.page_index, "page_size": payload.page_size, "search": payload.search})
            
            query = self.db.query(Role).filter(Role.is_deleted == False)
            
            if payload.search:
                search_term = f"%{payload.search}%"
                query = query.filter(Role.name.ilike(search_term))
                logger.debug(f"Applied search filter: {payload.search}", extra={"source": "role_service", "action": "search_applied", "search_term": payload.search})
                
            if payload.created_at:
                query = query.filter(Role.created_at == payload.created_at)
                logger.debug(f"Applied created_at filter: {payload.created_at}", extra={"source": "role_service", "action": "date_filter_applied"})

             # Ordering
            order_by_column = payload.order_by if payload.order_by else "created_at"
            # Validate column exists to prevent errors
            if not hasattr(Role, order_by_column):
                logger.warning(f"Invalid order_by column '{order_by_column}', using 'created_at'", extra={"source": "role_service", "action": "invalid_order_column", "requested_column": order_by_column})
                order_by_column = "created_at"
            order_func = getattr(getattr(Role, order_by_column), payload.order)()
            query = query.order_by(order_func)

            # Pagination
            total_count = query.count()
            logger.debug(f"Total roles found: {total_count}", extra={"source": "role_service", "action": "count_result", "total_count": total_count})
            
            if payload.page_size > 0:
                page_index = max(payload.page_index, 1)
                results = query.offset((page_index - 1) * payload.page_size).limit(payload.page_size).all()
                logger.debug(f"Applied pagination: offset={((page_index - 1) * payload.page_size)}, limit={payload.page_size}", 
                           extra={"source": "role_service", "action": "pagination_applied"})
            else:
                results = query.all()
                
            roles = [RoleResponse.model_validate(role) for role in results]
            
            logger.info(f"Successfully listed {len(roles)} roles out of {total_count} total", 
                       extra={"source": "role_service", "action": "list_roles_success", "returned_count": len(roles), "total_count": total_count})
            
            return roles, total_count
    
        except Exception as e:
            logger.error(f"List roles error: {str(e)}", extra={"source": "role_service", "action": "list_roles_error"}, exc_info=True)
            raise e 
            

