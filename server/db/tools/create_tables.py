import asyncio
import logging

from server.db.database import Base, async_engine
from server.db.models import users  # noqa: F401  # Ensure model metadata is loaded.

logger = logging.getLogger(__name__)


async def create_tables() -> None:
    """Create all database tables registered on SQLAlchemy metadata."""
    async with async_engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


async def main() -> None:
    """Run table creation with basic logging and error handling."""
    try:
        await create_tables()
        logger.info("Database tables created successfully")
    except Exception:
        logger.exception("Failed to create database tables")
        raise
    finally:
        await async_engine.dispose()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
