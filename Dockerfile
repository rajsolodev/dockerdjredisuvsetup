# Use slim Python base for smaller image size
FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:0.8.15 /uv /uvx /bin/

# Avoid .pyc files and enable unbuffered output
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /dockerdjredisuvsetup

# Copy pyproject.toml and uv.lock first (for caching deps)
COPY pyproject.toml /dockerdjredisuvsetup/
COPY uv.lock /dockerdjredisuvsetup/

# Sync dependencies with uv
RUN uv sync --locked

# Copy project files
COPY . /dockerdjredisuvsetup/