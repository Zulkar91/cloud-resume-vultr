# Stage 1: Build virtual environment with runtime dependencies only
FROM python:3.12-alpine AS builder

WORKDIR /build

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir fastapi==0.115.6 "uvicorn[standard]==0.34.0"

# Stage 2: Minimal production runtime image
FROM python:3.12-alpine AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    DB_PATH=/data/visits.db

WORKDIR /app

RUN addgroup -S appgroup && adduser -S appuser -G appgroup \
    && mkdir -p /data && chown -R appuser:appgroup /data /app

COPY --from=builder /opt/venv /opt/venv
COPY app.py .

USER appuser
VOLUME ["/data"]
EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
