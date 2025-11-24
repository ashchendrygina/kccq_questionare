"""
Скрипт, запускаемый перед запуском системы.
Ожидает запуска базы данных и создает сессию для проверки ее доступности.

См. prestart.sh
"""
import logging

from tenacity import (
    after_log,
    before_log,
    retry,
    stop_after_attempt,
    wait_fixed,
)
from sqlalchemy import text

from app.db.session import SessionLocal

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MAX_TRIES = 60 * 5  # 5 минут
WAIT_SECONDS = 1


@retry(
    stop=stop_after_attempt(MAX_TRIES),
    wait=wait_fixed(WAIT_SECONDS),
    before=before_log(logger, logging.INFO),
    after=after_log(logger, logging.WARN),
)
def init() -> None:
    """
    Функция проверки доступности базы данных.
    """
    try:
        db = SessionLocal()
        # Try to create session to check if DB is awake
        db.execute(text("SELECT 1"))
    except Exception as e:
        logger.error(e)
        raise e


def main() -> None:
    """
    Входная точка prestart скрипта.
    Вызывает функцию проверки доступности базы данных, которая повторяется
    до тех пор, пока не будет успешно выполнена или не будет достигнуто
    максимальное количество попыток.
    """
    logger.info("Initializing service")
    init()
    logger.info("Service finished initializing")


if __name__ == "__main__":
    main()
