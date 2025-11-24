"""
Скрипт, запускаемый после создания БД, для создания начальных данных.
"""
import logging

from app.db.init_db import init_db
from app.db.session import SessionLocal

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    """
    Входная точка скрипта.
    Создает сессию с БД и вызывает функцию создания начальных данных.
    """
    logger.info("Creating initial data")
    db = SessionLocal()
    init_db(db)
    db.close()
    logger.info("Initial data created")


if __name__ == "__main__":
    main()
