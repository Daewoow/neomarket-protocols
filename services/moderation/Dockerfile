FROM python:3.11-slim
COPY --from=ghcr.io/astral-sh/uv:0.5.21 /uv /bin/uv

WORKDIR /project

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

COPY packages/shared ./packages/shared
COPY services/moderation ./services/moderation

ENV PYTHONPATH="/project/packages/shared:/project/services/moderation"

CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
