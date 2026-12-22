FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY . .

RUN uv sync --locked --no-dev

ENV PYTHONUNBUFFERED=1

EXPOSE 8000

CMD ["sh", "-c", "uv run --no-sync fastmcp run src/avanza_mcp/__init__.py:mcp --transport http --host 0.0.0.0 --port ${PORT:-8000}"]
