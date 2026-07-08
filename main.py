from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from app.routers.v1.endpoints import router as api_router
from app.core.config import settings
from app.middleware import RequestContextMiddleware
from app.utils.logger import logger

# Initialize FastAPI app
app = FastAPI(
title=settings.app_name,
version=settings.app_version,
debug=settings.debug
)

# Log application startup
logger.info(f"Starting {settings.app_name} v{settings.app_version}", 
           extra={"source": "main", "action": "app_startup", "app_name": settings.app_name, "version": settings.app_version, "debug": settings.debug, "environment": settings.environment})

# Add Request Context Middleware for request ID tracking and logging
app.add_middleware(RequestContextMiddleware)
logger.info("Request Context Middleware added", extra={"source": "main", "action": "middleware_added", "middleware": "RequestContextMiddleware"})

# Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,  # Configure via CORS_ORIGINS in .env
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Request-ID"],
)
logger.info(f"CORS Middleware added with origins: {settings.cors_origins_list}", extra={"source": "main", "action": "middleware_added", "middleware": "CORSMiddleware", "cors_origins": settings.cors_origins_list})

@app.get("/")
async def read_root():
    logger.info("Root endpoint accessed", extra={"source": "main", "action": "root_endpoint"})
    return {"Hello": "World", "app": settings.app_name, "version": settings.app_version, "environment": settings.environment}

# Include API router
app.include_router(api_router, prefix=settings.api_prefix)
logger.info(f"API router included with prefix: {settings.api_prefix}", extra={"source": "main", "action": "router_added", "api_prefix": settings.api_prefix})

if __name__ == "__main__":
    logger.info(f"Starting Uvicorn server on 0.0.0.0:8000 in {settings.environment} mode", 
               extra={"source": "main", "action": "server_start", "host": "0.0.0.0", "port": 8000, "reload": True, "environment": settings.environment})
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)