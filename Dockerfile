FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Зависимости отдельным слоем: пока requirements.txt не менялся, Docker берёт их из кэша
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --no-create-home app
USER app

EXPOSE 8000
CMD ["sh", "-c", "alembic upgrade head && exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
