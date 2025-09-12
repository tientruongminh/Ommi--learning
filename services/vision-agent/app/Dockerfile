# services/vision-agent/Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY ./app /app/app
RUN pip install --no-cache-dir fastapi uvicorn[standard] pydantic
ENV PYTHONUNBUFFERED=1