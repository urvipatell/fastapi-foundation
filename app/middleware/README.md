# Middleware

This directory contains custom middleware for the FastAPI application.

## Request Context Middleware

**Purpose:** Adds request tracking, logging, and request ID management to all incoming requests.

**Features:**
- Generates unique request ID for each request (or uses existing `X-Request-ID` header)
- Stores request ID in context variables for use throughout the request lifecycle
- Logs incoming requests with method, path, query params, and client IP
- Logs response with status code and request duration
- Adds `X-Request-ID` header to all responses
- Handles errors gracefully with detailed logging

**Usage:**
The middleware is automatically applied to all routes. Access the request ID via:
```python
from fastapi import Request

def my_route(request: Request):
    request_id = request.state.request_id
```

Or in logging:
```python
from app.utils.context import get_request_id

request_id = get_request_id()  # Available anywhere in the request context
```

## CORS Middleware

**Purpose:** Handles Cross-Origin Resource Sharing (CORS) for browser-based clients.

**Configuration:**
Configure allowed origins in your `.env` file:
```
CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]
```

**Features:**
- Configurable allowed origins
- Supports credentials
- Allows all HTTP methods and headers
- Exposes `X-Request-ID` header to clients

**Default Settings:**
- `allow_origins`: Configured via `CORS_ORIGINS` env var (defaults to `["*"]`)
- `allow_credentials`: `True`
- `allow_methods`: `["*"]`
- `allow_headers`: `["*"]`
- `expose_headers`: `["X-Request-ID"]`

## Middleware Order

Middleware is applied in reverse order of registration. Current order:
1. **CORS Middleware** (applied last, runs first)
2. **Request Context Middleware** (applied first, runs after CORS)

This ensures CORS headers are properly set before request processing begins.
