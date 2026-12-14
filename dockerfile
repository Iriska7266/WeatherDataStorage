FROM clickhouse/clickhouse-server:latest

# Задаём пользователя и пароль по умолчанию
ENV CLICKHOUSE_USER=default
ENV CLICKHOUSE_PASSWORD=1234
ENV CLICKHOUSE_DEFAULT_ACCESS_MANAGEMENT=1

# Копируем скрипт инициализации витрины (он выполнится автоматически при первом старте)
COPY star_db_init.sql /docker-entrypoint-initdb.d/

EXPOSE 8123 9000
