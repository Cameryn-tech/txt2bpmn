# txt2bpmn - BPMN Generator 🔄

Веб-приложение, которое превращает текстовое описание бизнес-процесса в готовую BPMN-диаграмму. 
Пользователь пишет, как устроен процесс простыми словами, а система генерирует визуальную схему в формате PNG.

## ✨ Как это работает

1. **Фронтенд**: Пользователь вводит описание процесса в чат-интерфейсе.
2. **Бэкенд (FastAPI)**: Принимает запрос и отправляет его в LLM (через агрегатор ZvenoAI).
3. **AI-модель**: На основе системного промпта генерирует код в синтаксисе **PiperFlow**.
4. **ProcessPiper**: Превращает код PiperFlow в изображение (PNG).
5. **Результат**: Картинка возвращается на фронтенд и отображается в специальном блоке.

## 🛠️ Технологии

* **Бэкенд**: Python, FastAPI, Pydantic
* **Фронтенд**: HTML, CSS, Vanilla JavaScript (без фреймворков)
* **AI**: OpenAI SDK (совместимый с ZvenoAI API)
* **Рендеринг диаграмм**: [ProcessPiper](https://github.com/csgoh/processpiper)

## 🚀 Быстрый старт

### Вариант 1: Локальный запуск (для разработки)

1. **Клонирование репозитория**
    ```bash
    git clone https://github.com/Cameryn-tech/txt2bpmn.git
    cd txt2bpmn
    ```

2. **Настройка окружения**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Для Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    ```

3. **Настройка переменных окружения**
    Создайте .env в корне проекта:
    ```env
    ZVENOAI_API_KEY=ваш_ключ_здесь
    LOG_LEVEL=INFO
    ```

4. **Запуск приложения**
    ```bash
    cd src
    uvicorn backend.main:app --reload --port 54210
    ```
    Откройте [http://localhost:54210](http://localhost:54210)

### Вариант 2: Запуск через Docker (для развертывания)

Этот способ не требует установки Python на вашу машину — все уже упаковано в образ.

> **Важно:** перед запуском создайте файл `.env` в корне проекта (скопируйте `.env.example` и впишите свой API-ключ ZVENOAI_API_KEY).

1. **Сборка образа**
    ```bash
    docker build -t txt2bpmn .
    ```

2. **Запуск контейнера**
    ```bash
    docker run -d -p 54210:54210 --env-file .env --name bpmn-app txt2bpmn
    ```

3. **Проверка**
    Откройте [http://localhost:54210](http://localhost:54210)
    *Если контейнер не запустился, проверьте логи:*
    ```bash
    docker logs bpmn-app
    ```