# DogBot chat API image (story 5.2, ADR-007). Built, tested and published by
# .github/workflows/image.yml; fruehlux runs it (docs/deployment/requirements.md).
# The base image is pinned by digest; Dependabot keeps it current.
# Runs as non-root on a read-only root file system and contains no keys:
# OPENAI_API_KEY arrives as an environment variable at runtime.

FROM python:3.15-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d AS build
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
RUN pip install --no-cache-dir uv==0.11.32
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-install-project

FROM python:3.15-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d
ENV PATH=/app/.venv/bin:$PATH PYTHONPATH=/app/app PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY --from=build /app/.venv /app/.venv
# The application reads knowledge/ next to app/ (app/dogbot/knowledge.py).
COPY app/dogbot /app/app/dogbot
COPY knowledge /app/knowledge
RUN python -m compileall -q /app/app
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn", "dogbot.api:app", "--host", "0.0.0.0", "--port", "8000", "--no-server-header"]
