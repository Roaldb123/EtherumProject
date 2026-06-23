FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
ENV DBT_PROFILES_DIR=/app/profiles

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git \
        ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir dbt-bigquery

COPY profiles.yml /app/profiles/profiles.yml
COPY . /app/eth/

WORKDIR /app/eth

RUN ls -la /app/eth
RUN dbt deps

ENTRYPOINT ["dbt"]
CMD ["run", "--target", "gcp"]
