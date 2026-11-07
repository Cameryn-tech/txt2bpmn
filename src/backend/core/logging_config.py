import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Путь к директории logs/ в корне проекта
LOG_DIR = Path(__file__).parents[3] / "logs"

def setup_logging(level: str = "INFO") -> None:
    """
    Настраивает корневой логгер:
    Консоль + файл с ротацией
    """

    # Защита от повторной настройки (актуально при uvicorn --reload)
    root = logging.getLogger()
    if root.handlers:
        return

    LOG_DIR.mkdir(exist_ok=True)
    log_file = LOG_DIR / "app.log"

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Консоль
    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(formatter)

    # Файл с ротацией (5 МБ, 3 резервные копии)
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes= 5_000_000,
        backupCount=3,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    root.setLevel(level.upper())
    root.addHandler(console)
    root.addHandler(file_handler)

    # Приглушение шумов сторонних логгеров
    for noisy in ("urllib3", "httpx", "openai", "uvicorn.access"):
        logging.getLogger(noisy).setLevel(logging.WARNING)