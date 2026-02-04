# Stage 1: Builder
FROM python:3.11-slim-buster as builder

WORKDIR /app

# Create a virtual environment
RUN python -m venv /opt/venv
# Activate venv and install dependencies
ENV PATH="/opt/venv/bin:$PATH"
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Final image
FROM python:3.11-slim-buster

WORKDIR /app

# Copy the virtual environment from the builder stage
COPY --from=builder /opt/venv /opt/venv

# Set PATH to include the virtual environment's bin directory
ENV PATH="/opt/venv/bin:$PATH"

# Copy application code
COPY . .

# Expose the port FastAPI runs on
EXPOSE 8000

# Command to run the application using Uvicorn
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
