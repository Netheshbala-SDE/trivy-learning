# Build stage: build tools stay out of the final image
FROM python:3.13-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN python -m venv /venv && /venv/bin/pip install --no-cache-dir -r requirements.txt \
    && /venv/bin/pip uninstall -y pip

# Runtime stage. In production, pin the base by digest: python:3.13-slim@sha256:<digest>
FROM python:3.13-slim
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/* \
    && pip uninstall -y pip \
    && useradd --system --uid 10001 appuser
WORKDIR /srv
COPY --from=builder /venv /venv
COPY app ./app
USER 10001
EXPOSE 8000
HEALTHCHECK CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
CMD ["/venv/bin/gunicorn", "--bind", "0.0.0.0:8000", "app.main:app"]
