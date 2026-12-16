# Use the proposed Python 3.14 Debian Slim base image.
FROM python:3.14.11-slim-trixie

# Apply available operating system package updates
# and remove unnecessary package index files.
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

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

# Expose the FastAPI application port.
EXPOSE 8000

# Start the CloudOps ServiceDesk application.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]