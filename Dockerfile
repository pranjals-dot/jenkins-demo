FROM python:3.12-slim
RUN useradd -m appuser
WORKDIR /app
COPY app.py .
USER appuser
CMD ["python", "app.py"]
