"""Unified API response helpers for Boardly.

Same ergonomics as the rest of the app expects — `SuccessResponse.response(...)`
and `ErrorResponse.response(...)` build a `JSONResponse` for you — but using
Boardly's envelope shape (the one already produced by
`app.middleware.exceptions` and the auth middleware) so every response across the
app is consistent:

    success:  { "success": true,  "message", "data", <pagination?>, "request_id" }
    error:    { "success": false, "error": { "message", "status_code", <detail?> }, "request_id" }

`request_id` is pulled from the request-scoped context (set by LoggingMiddleware)
so responses are traceable back to their log lines.
"""

import json
from datetime import date, datetime
from typing import Any, List, Optional, Union
from uuid import UUID

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.utils.context import get_request_id


class CustomJSONEncoder(json.JSONEncoder):
    """Serialize the types Pydantic/SQLAlchemy hand us that json can't natively."""

    def default(self, obj):
        if isinstance(obj, UUID):
            return str(obj)
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return super().default(obj)


class JSONConverter:
    """Recursively turn models/UUIDs/datetimes into plain JSON-able values."""

    @staticmethod
    def convert_to_dict(obj):
        if hasattr(obj, "model_dump"):
            return obj.model_dump(mode="json")
        if isinstance(obj, dict):
            return {k: JSONConverter.convert_to_dict(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [JSONConverter.convert_to_dict(item) for item in obj]
        if isinstance(obj, UUID):
            return str(obj)
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return obj


def _to_json_content(payload: dict) -> dict:
    """Drop None values except for 'data' field, then round-trip through CustomJSONEncoder so UUID/date
    fields become strings before JSONResponse serializes them."""
    cleaned = {k: v for k, v in payload.items() if v is not None or k == 'data'}
    return json.loads(json.dumps(cleaned, cls=CustomJSONEncoder))


class ValidationError(BaseModel):
    field: str
    message: str


class ErrorResponse(BaseModel):
    """Boardly error envelope: {success, error:{message, status_code, detail?}, request_id}."""

    success: bool = Field(False, description="Always false for errors")
    error: dict = Field(..., description="message + status_code (+ optional detail)")
    request_id: Optional[str] = Field(None, description="Trace id, matches the logs")

    @classmethod
    def response(
        cls,
        status_code: int,
        message: str,
        detail: Optional[Any] = None,
    ) -> JSONResponse:
        """Build an error JSONResponse.

        :param status_code: HTTP status (401, 403, 404, 422, 500, ...)
        :param message: human-readable error message
        :param detail: optional extra info (e.g. list of field validation errors)
        """
        error: dict = {"message": message, "status_code": status_code}
        if detail is not None:
            error["detail"] = detail

        body = {
            "success": False,
            "error": error,
            "request_id": get_request_id(),
        }
        return JSONResponse(content=_to_json_content(body), status_code=status_code)

    @classmethod
    def handle(cls, request: Request, exc: RequestValidationError) -> JSONResponse:
        """Adapter for FastAPI's RequestValidationError -> our error envelope."""
        validation_errors = []
        for error in exc.errors():
            field_name = error["loc"][-1]
            validation_errors.append(
                {"field": str(field_name), "message": f"{field_name}: {error['msg']}"}
            )
        return cls.response(
            status_code=422,
            message="Validation failed",
            detail=validation_errors,
        )


class SuccessResponse(BaseModel):
    """Boardly success envelope: {success, message, data, <pagination?>, request_id}."""

    success: bool = Field(True, description="Always true for success")
    message: str = Field(..., description="Success message")
    data: Any = Field(None, description="Response payload (object or list)")
    total_count: Optional[int] = Field(None, description="Total number of records")
    total_pages: Optional[int] = Field(None, description="Total number of pages")
    page_index: Optional[int] = Field(None, description="Current page number")
    page_size: Optional[int] = Field(None, description="Items per page")
    request_id: Optional[str] = Field(None, description="Trace id, matches the logs")

    @classmethod
    def response(
        cls,
        status_code: int = 200,
        message: str = "Success",
        data: Union[List[dict], dict, Any] = None,
        total_count: Optional[int] = None,
        total_pages: Optional[int] = None,
        page_index: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> JSONResponse:
        """Build a success JSONResponse.

        `data` may be a single object or a list; both are normalized via
        JSONConverter so models / UUIDs / datetimes serialize cleanly. Pagination
        fields are included only when provided.
        """
        data = JSONConverter.convert_to_dict(data)

        body = {
            "success": True,
            "message": message,
            "data": data,
            "total_count": total_count,
            "total_pages": total_pages,
            "page_index": page_index,
            "page_size": page_size,
            "request_id": get_request_id(),
        }
        return JSONResponse(content=_to_json_content(body), status_code=status_code)
