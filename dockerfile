FROM clickhouse/clickhouse-server:latest

# Compose supplies ClickHouse credentials and database name from .env.
COPY SQL/DM_layout/DM_db_init_docker.sql /docker-entrypoint-initdb.d/10-dm-init.sql

EXPOSE 8123 9000
