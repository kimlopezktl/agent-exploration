FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Install dependencies and local `data_science` package from lockfile
# README.md is referenced by pyproject.toml for hatchling wheel metadata
COPY pyproject.toml uv.lock README.md ./
COPY data_science/ ./data_science/
RUN uv sync --frozen --no-dev

# Copy the Digital Twin app and its knowledge base
COPY digital_twin/app.py digital_twin/context.py digital_twin/styles.py digital_twin/tools.py ./digital_twin/
COPY digital_twin/twin/ ./digital_twin/twin/

WORKDIR /app/digital_twin

ENV GRADIO_SERVER_NAME="0.0.0.0"
ENV GRADIO_SERVER_PORT="7860"
ENV PYTHONUNBUFFERED="1"

EXPOSE 7860

CMD ["/app/.venv/bin/python", "app.py"]
