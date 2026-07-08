import logging
import json
import uuid
import sys
from datetime import datetime
from typing import Any, Dict
from fastapi import Request
from app.core.config import settings
from app.utils.context import get_request_id


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        # Get request_id from context
        request_id = get_request_id()

        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "request_id": request_id or str(uuid.uuid4()),
            "service": settings.app_name,
            "environment": settings.environment,
            "message": record.getMessage(),
            "logger": record.name,
            "path": getattr(record, "path", None),
            "method": getattr(record, "method", None),
            "duration_ms": getattr(record, "duration_ms", None),
            "status_code": getattr(record, "status_code", None),
            "source": getattr(record, "source", None),
            "payload": getattr(record, "payload", None),
        }

        # Define the base fields that are already handled above
        base_fields = {
            'name', 'msg', 'args', 'levelname', 'levelno', 'pathname', 'filename',
            'module', 'lineno', 'funcName', 'created', 'msecs', 'relativeCreated',
            'thread', 'threadName', 'processName', 'process', 'message', 'exc_info',
            'exc_text', 'stack_info', 'path', 'method', 'duration_ms', 'status_code',
            'source', 'payload', 'taskName',
        }

        # Add any extra fields that were passed via the extra parameter
        for key, value in record.__dict__.items():
            if key not in base_fields and not key.startswith('_'):
                log_data[key] = value

        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data)


class CustomLogger:
    def __init__(self):
        self.logger = logging.getLogger(settings.app_name)
        self.logger.setLevel(getattr(logging, settings.log_level.upper(), logging.INFO))
        # Don't double-emit through the root logger.
        self.logger.propagate = False
        self.setup_handlers()

    def setup_handlers(self):
        # Remove existing handlers
        self.logger.handlers = []

        # JSON formatter
        formatter = JsonFormatter()

        if settings.environment == "local":
            # Console handler for local development.
            # Force UTF-8 so non-ASCII never trips the Windows console codec.
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8")
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)
        else:
            self._add_cloud_handler(formatter)

    def _add_cloud_handler(self, formatter: logging.Formatter) -> None:
        """CloudWatch handler for deployed environments.

        boto3 / cloudwatch are imported lazily so local dev doesn't need them
        installed. If anything is missing or misconfigured, fall back to console
        so the app never fails to start because of logging.
        """
        try:
            from cloudwatch import cloudwatch  # noqa: WPS433 (lazy import on purpose)

            handler = cloudwatch.CloudwatchHandler(
                log_group=f"{settings.app_name}_{settings.environment}",
                log_stream=datetime.now().strftime("%Y-%m-%d"),
                access_id=settings.aws_access_key_id,
                access_key=settings.aws_secret_access_key,
                region=settings.aws_region,
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
        except Exception:  # missing deps / creds — never crash on logging setup
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)
            self.logger.warning(
                "CloudWatch logging unavailable; falling back to console",
                extra={"source": "logger"},
            )

    def get_request_data(self, request: Request) -> Dict[str, Any]:
        return {
            "request_id": getattr(request.state, "request_id", str(uuid.uuid4())),
            "path": request.url.path,
            "method": request.method,
            "ip": request.client.host,
            "user_id": getattr(request.state, "current_user", {}).get("sub", None),
        }

    def info(self, message: str, extra: Dict[str, Any] = None):
        self._log(logging.INFO, message, extra)

    def error(self, message: str, extra: Dict[str, Any] = None, exc_info=None):
        self._log(logging.ERROR, message, extra, exc_info)

    def critical(self, message: str, extra: Dict[str, Any] = None, exc_info=None):
        self._log(logging.CRITICAL, message, extra, exc_info)

    def warning(self, message: str, extra: Dict[str, Any] = None):
        self._log(logging.WARNING, message, extra)

    def debug(self, message: str, extra: Dict[str, Any] = None):
        self._log(logging.DEBUG, message, extra)

    def _log(self, level: int, message: str, extra: Dict[str, Any] = None, exc_info=None):
        extra = extra or {}
        self.logger.log(level, message, extra=extra, exc_info=exc_info)


logger = CustomLogger()
