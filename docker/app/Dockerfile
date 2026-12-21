# Use the Python 3.14 Debian Slim base image.
FROM python:3.14.11-slim-trixie

# Apply available operating system package updates
# and remove unnecessary package index files.
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

# Create a dedicated non-root application user and group.
RUN groupadd --gid 10001 cloudops \
    && useradd --uid 10001 \
        --gid cloudops \
        --create-home \
        --shell /usr/sbin/nologin \
        cloudops

# Create a dedicated writable application logging directory.
RUN mkdir -p /var/log/cloudops \
    && chown cloudops:cloudops /var/log/cloudops \
    && chmod 750 /var/log/cloudops

# Configure Python runtime behaviour and application logging.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    LOG_DIRECTORY=/var/log/cloudops

# Configure the application working directory.
WORKDIR /app

# Copy application dependency requirements.
COPY requirements.txt .

# Upgrade packaging tools, install application dependencies,
# validate dependency consistency and remove pip from runtime.
RUN python -m pip install --no-cache-dir --upgrade \
    pip==26.3.1 \
    setuptools==84.2.1 \
    && python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip check \
    && python -m pip uninstall -y pip

# Copy application source code.
COPY . .

# Restrict application execution to the non-root user.
USER cloudops

# Expose the FastAPI application port.
EXPOSE 8000

# Start the CloudOps ServiceDesk application.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]