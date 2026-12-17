ARG PYTHON_IMAGE=python:3.13.18-slim-trixie
FROM ${PYTHON_IMAGE} AS construction
WORKDIR /code
RUN apt-get update && apt-get install -y --no-install-recommends gcc libmariadb-dev pkg-config && rm -rf /var/lib/apt/lists/*
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY dependances.txt versions.txt ./
RUN pip install --no-cache-dir -r dependances.txt && pip check

FROM construction AS construction-tests
COPY dependances-tests.txt ./
RUN pip install --no-cache-dir -r dependances-tests.txt && pip check

FROM ${PYTHON_IMAGE} AS execution
WORKDIR /code
RUN apt-get update && apt-get install -y --no-install-recommends libmariadb3 && rm -rf /var/lib/apt/lists/*
ENV PATH="/opt/venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY app ./app

FROM execution AS api
COPY --from=construction /opt/venv /opt/venv
EXPOSE 8080
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]

FROM execution AS tests
COPY --from=construction-tests /opt/venv /opt/venv
COPY tests ./tests
CMD ["pytest", "-v"]