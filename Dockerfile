FROM python:3.10-slim

WORKDIR /app
COPY . /app

RUN pip install psutil

ENV MODE=generate
ENV PROCESS_FILTER=".*"

CMD ["python", "main.py"]
