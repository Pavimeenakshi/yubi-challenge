FROM python:3.12.8-slim
WORKDIR /app
COPY src src
COPY tests tests
CMD ["python", "-m", "src.main"]
