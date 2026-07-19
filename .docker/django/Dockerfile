FROM python:3.14-slim-bookworm AS base

ARG APPLICATION_UID=1000
ARG APPLICATION_GID=1000

# Notice we added the venv path to the start of our PATH
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    POETRY_VERSION=1.8.2 \
    POETRY_HOME="/opt/poetry" \
    POETRY_NO_INTERACTION=1 \
    VIRTUAL_ENV="/home/django/venv" \
    PATH="/home/django/venv/bin:/opt/poetry/bin:$PATH" \
    PYTHONPATH="/app"

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl libpq-dev gcc && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Install Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -

# Create a non-root user
RUN groupadd -g ${APPLICATION_GID} django && \
    useradd -u ${APPLICATION_UID} -g django -m django

# Set up the application directory
RUN mkdir /app && chown django:django /app
WORKDIR /app

USER django

# Create a virtual environment safely outside the /app volume mount
RUN python -m venv /home/django/venv

# Copy dependency files FIRST for Docker layer caching
COPY --chown=django:django pyproject.toml poetry.lock* ./

# Install production dependencies (Poetry will automatically use the venv we just created and added to PATH)
RUN poetry install --no-root --only main

# ---------------------------------------------------------
# DEVELOPMENT STAGE
# ---------------------------------------------------------
FROM base AS dev

# Install development dependencies (Ruff, Pytest, etc.)
RUN poetry install --no-root

# Copy application files (overridden by volume in compose, but good for base image)
COPY --chown=django:django ./html /app

# Run the Django development server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8080"]

# ---------------------------------------------------------
# PRODUCTION STAGE
# ---------------------------------------------------------
FROM base AS prod

COPY --chown=django:django ./html /app

# Collect static files (requires standard Django setup in settings.py)
# RUN python manage.py collectstatic --noinput

# Run the production WSGI server
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "3", "djangotutorial.wsgi:application"]