"""Database connection setup and session management."""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.utils.logger import logger

# Create SQLAlchemy engine with connection pooling
engine = create_engine(
    settings.database_url,
    pool_size=10, # Number of persistent connections
    max_overflow=20, # Extra temporary connections
    pool_timeout=30, # Wait time for a connection before timeout
    pool_pre_ping=True,
    pool_recycle=1800,
    echo=settings.debug,  # Log SQL queries in debug mode
    connect_args={
        "connect_timeout": 60,  # Seconds to establish connection
    }
)

# Log database connection setup
logger.info(f"Database engine created for {settings.app_name}", 
           extra={"source": "database", "action": "engine_created", "database_url_masked": settings.database_url.split('@')[-1] if '@' in settings.database_url else "local"})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency to get database session."""
    db = SessionLocal()
    try:
        logger.debug("Database session opened", extra={"source": "database", "action": "session_opened"})
        yield db
    except Exception as e:
        logger.error(f"Database session error: {str(e)}", extra={"source": "database", "action": "session_error"}, exc_info=True)
        db.rollback()
        raise
    finally:
        logger.debug("Database session closed", extra={"source": "database", "action": "session_closed"})
        db.close()

