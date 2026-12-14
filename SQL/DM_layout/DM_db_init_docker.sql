CREATE DATABASE IF NOT EXISTS dm;

-- 1. Измерение: Города (из hub_cities + sat_cities)
CREATE TABLE IF NOT EXISTS dm.dim_city
(
    city_id UInt32,
    city_name String,
    latitude Decimal(9, 6),
    longitude Decimal(9, 6),
    timezone LowCardinality(String),
    load_datetime DateTime
)
ENGINE = ReplacingMergeTree(load_datetime)
ORDER BY city_id;

-- 2. Измерение: Календарные даты
CREATE TABLE IF NOT EXISTS dm.dim_date
(
    date_key UInt32,
    full_date Date,
    year UInt16,
    quarter UInt8,
    month UInt8,
    month_name LowCardinality(String),
    day_of_month UInt8,
    day_of_week UInt8,
    is_weekend UInt8
)
ENGINE = ReplacingMergeTree()
ORDER BY date_key;

-- 3. Измерение: Время суток (24 часа)
CREATE TABLE IF NOT EXISTS dm.dim_time
(
    time_key UInt8,
    hour_label String,
    part_of_day LowCardinality(String)
)
ENGINE = ReplacingMergeTree()
ORDER BY time_key;

-- 4. Таблица фактов: Почасовые погодные наблюдения (из DDS)
CREATE TABLE IF NOT EXISTS dm.fact_weather_records
(
    city_id UInt32,
    date_key UInt32,
    time_key UInt8,
    record_id UInt32,
    record_datetime DateTime,
    wind_direction_str LowCardinality(String),
    temperature Decimal(3, 1),
    humidity UInt8,
    wind_speed Decimal(4, 1),
    wind_direction_degree UInt16,
    precipitation_total Decimal(5, 1),
    surface_pressure Decimal(5, 1),
    rainfall Decimal(5, 1),
    snowfall Decimal(5, 1),
    load_datetime DateTime
)
ENGINE = ReplacingMergeTree(load_datetime)
ORDER BY (city_id, record_datetime);

-- Заполнение справочника времени (24 часа)
INSERT INTO dm.dim_time
SELECT
    number AS time_key,
    concat(leftPad(toString(number), 2, '0'), ':00') AS hour_label,
    multiIf(
        number BETWEEN 0 AND 5, 'Night',
        number BETWEEN 6 AND 11, 'Morning',
        number BETWEEN 12 AND 17, 'Afternoon',
        'Evening'
    ) AS part_of_day
FROM numbers(24);

-- Заполнение справочника дат на весь 2026 год
INSERT INTO dm.dim_date
SELECT
    toYYYYMMDD(d) AS date_key,
    d AS full_date,
    toYear(d) AS year,
    toQuarter(d) AS quarter,
    toMonth(d) AS month,
    dateName('month', d) AS month_name,
    toDayOfMonth(d) AS day_of_month,
    toDayOfWeek(d) AS day_of_week,
    if(toDayOfWeek(d) IN (6, 7), 1, 0) AS is_weekend
FROM (
    SELECT toDate('2026-01-01') + number AS d
    FROM numbers(365)
);
