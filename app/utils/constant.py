from enum import Enum


class Roles(str, Enum):
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    MANAGER = "manager"
    EMPLOYEE = "employee"


UNEXPECTED_ERROR = "An unexpected error occurred: {error_details}"

USER_NOT_FOUND = "User not found"
USER_CREATE_SUCCESS = "User created successfully"
USER_RETRIEVE_SUCCESS = "User retrieved successfully"
USER_UPDATE_SUCCESS = "User updated successfully"
USER_DELETE_SUCCESS = "User deleted successfully"
USER_ALREADY_EXISTS = "User with the provided email already exists"

ROLE_NOT_FOUND = "Role not found"
ROLE_ALREADY_EXISTS = "Role name already exists"
ROLE_CREATE_SUCCESS = "Role created successfully"
ROLE_RETRIEVE_SUCCESS = "Role retrieved successfully"
ROLE_UPDATE_SUCCESS = "Role updated successfully"
ROLE_DELETE_SUCCESS = "Role deleted successfully"

