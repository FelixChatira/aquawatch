FROM python:3.13-slim

WORKDIR /app

ENV HOME=/tmp

RUN useradd --create-home appuser

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY  --chown=appuser:appuser . .

USER appuser

EXPOSE 5000

CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 2 --worker-tmp-dir /tmp app:app"]
