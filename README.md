# airflow3-sandbox
Tutorial project from The Definitive Guide to Apache Airflow 3x


## Setting up Airflow Environment with Docker Compose
- Office Apache Airflor Docker Compose
    - `curl -LfO 'https://airflow.apache.org/docs/apache-airflow/stable/docker-compose.yaml'`

- Initialize the DB and create resources usign the init helper in the compose file
    - `docker compose up airflow-init`

- Once initialization succeeds, bring up the full stack in detached mode
    - `docker compose up -d`

- Tail logs for troubleshooting
    - `docker compose logs -f airflow-apiserver airflow-scheduler postgres`

- Check the API health
    - `curl -sS http://localhost:8080/api/v2/monitor/health | jq`

- -v deletes volumes (including the old metadata DB)
- db reset recreates the DB from scratch using Airflow 3 migrations
- Everything is aligned → API server comes up healthy
    - docker compose down -v
    - docker compose run --rm airflow-apiserver airflow db reset
    - docker compose up