FROM python:3.9-slim

WORKDIR /app

COPY parser.py .
COPY nginx.log .


CMD ["python", "parser.py"]