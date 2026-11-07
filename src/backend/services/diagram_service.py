from io import BytesIO
import time

from processpiper.text2diagram import render
from backend.services.llm_service import get_ai_response, LLMServiceError
import logging

# Логгер модуля
logger = logging.getLogger(__name__)


class DiagramServiceError(Exception):
    pass


async def text_to_bpmn_image(user_text: str, system_prompt: str) -> bytes:
    """
    На основе пользовательского текста (запроса) и системного промпта для AI модели функция 
    возвращает байты PNG-изображения для корректного отображения диаграммы на фронтенде.
    С помощью AI модели через get_ai_response получает инструкцию PiperFlow,
        необходимую для рендера PNG-изображения диаграммы и последующей конвертации его
        в байты.

    Общая цепочка действий:
    user_text + system_prompt -> piperflow_code -> image -> (конвертация) png_bytes
    """

    # Замер времени работы функции для логирования
    start_time = time.perf_counter()


    # Получение PiperFlow через AI модель
    try:
        piperflow_code = await get_ai_response(user_text, system_prompt)
        logger.debug("PiperFlow код (первые 200 символов): $s", piperflow_code[:200])
    except LLMServiceError as exc:
        logger.exception("Модель не смогла сгенерировать PiperFlow код")
        raise DiagramServiceError(f"LLM не смогла сгенерировать PiperFlow: {exc}") from exc

    # Генерация BPMN-диаграммы с помощью полученной инструкции PiperFlow
    try:
        _, image = render(piperflow_code)
    except Exception as exc:
        logger.exception("ProcessPiper не смог отрендерить PiperFlow")
        raise DiagramServiceError(f"Ошибка рендеринга диаграммы: {exc}") from exc

    # Конвертация изображения PNG в png-байты
    try:
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        png_bytes = buffer.getvalue()
    except Exception as exc:
        raise DiagramServiceError(f"Ошибка конвертации в PNG: {exc}") from exc

    # Замер времени работы функции для логирования
    end_time = time.perf_counter() - start_time
    logger.info(
        "Диаграмма сгенерирована -> размер=%d байт, время=%.2fs",
        len(png_bytes), end_time
    )

    return png_bytes