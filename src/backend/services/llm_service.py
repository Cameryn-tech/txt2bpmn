from openai import AsyncOpenAI, APITimeoutError, APIConnectionError, APIError
from backend.core.config import settings
import logging

# Логгер модуля
logger = logging.getLogger(__name__)

client = AsyncOpenAI(
    base_url=settings.zvenoai_base_url,
    api_key=settings.zvenoai_api_key,
    timeout=settings.llm_timeout,
    max_retries=0
)

class LLMServiceError(Exception):
    pass

async def get_ai_response(user_text: str, system_prompt: str) -> str:
    """
    Асинхронно запрашивает PiperFlow у доступной AI-модели.
    Перебирает модели из settings.llm_models
    """
    
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_text}
    ]

    last_error = None

    for model in settings.llm_models:
        try:
            response = await client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=settings.llm_temperature
            )
            content = response.choices[0].message.content
            if content and content.strip():
                logger.info("Успех с моделью %s | длина ответа=%d", model, len(content))
                return content

            logger.warning("Модель %s вернула пустой ответ", model)
            last_error = LLMServiceError(f"Модель {model} вернула пустой ответ")

        except APITimeoutError as exc:
            logger.warning("Таймаут модели %s: %s", model, exc)
            last_error = exc
        except APIConnectionError as exc:
            logger.warning("Ошибка соединения с моделью %s: %s", model, exc)
            last_error = exc
        except APIError as exc:
            logger.warning("Ошибка API для модели %s: %s", model, exc)
            last_error = exc

    raise LLMServiceError(f"Все модели недоступны. Последняя ошибка: {last_error}")