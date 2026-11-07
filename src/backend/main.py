from pathlib import Path
from pydantic import BaseModel
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles

from backend.core.prompts import SYSTEM_PROMPT
from backend.core.config import settings
from backend.core.logging_config import setup_logging
from backend.services.diagram_service import text_to_bpmn_image

# Задается корневой логгер
setup_logging(settings.log_level)
# Создание логгера модуля main
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(
        "Приложение запущено | модели=%s | log_level=%s",
        settings.llm_models, settings.log_level
    )
    yield
    logger.info("Приложение остановлено")

app = FastAPI(lifespan=lifespan)

# pydantic-модель для эндпоинта в fastapi
class GenerateRequest(BaseModel):
    description: str

# Эндпоинт с POST-запросом
# Получает текст пользователя и отдает фронтенду png-байты BPMN-диаграммы для отображения
@app.post("/generate")
async def generate(req: GenerateRequest) -> Response:
    user_text = req.description.strip()
    logger.debug("Запрос на генерацию <- длина описания=%d", len(user_text))
    if not user_text:
        raise HTTPException(status_code=422, detail="Описание процесса не может быть пустым")

    try:
        image_bytes = await text_to_bpmn_image(user_text, SYSTEM_PROMPT)
    except Exception:
        logger.exception("Ошибка при генерации диаграммы")
        raise HTTPException(status_code=500, detail="Не удалось сгенерировать диаграмму")

    return Response(content=image_bytes, media_type="image/png")


# Статические файлы fastapi ОБЯЗАТЕЛЬНО после эндпоинтов
frontend_dir = Path(__file__).parent.parent / "frontend"
app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")