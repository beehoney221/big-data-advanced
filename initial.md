# Запуск
##  Шаг 1: Создайте Docker-сеть
```cmd
docker network create bda-network
```
##  Шаг 2: Запустите PostgreSQL

```
docker run -d --name big-data-postgres --network bda-network -e POSTGRES_DB=bda -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:14
```
## Шаг 3: Запустите MySQL
```
docker run -d --name big-data-mysql --network bda-network -e MYSQL_DATABASE=bda -e MYSQL_ROOT_PASSWORD=root -p 3306:3306 mysql:8.0
```

## Шаг 4: Сборка образа

```
docker build --no-cache -t big-data -f ./Dockerfile .
```

## Шаг 5: Запуск приложения

```
docker run --rm --network bda-network big-data
```

## Шаг 6: Запуск дашборда 

```
docker run --rm -p 8501:8501 --network bda-network big-data /usr/local/bin/streamlit run src/dashboard.py --server.address=0.0.0.0 --server.port=8501
```

# Проверка
## Под ключение к  MySQL
```
docker exec -it big-data-mysql mysql -u root -p
# root
```
```
SHOW DATABASES;

USE bda;

SHOW TABLES;
```
## Подключение к  PostgreSql
```
docker exec -it big-data-postgres psql -U postgres -d bda
```
```
\dt s_sql_dds.*
SELECT * FROM s_sql_dds.t_dim_customer LIMIT 5;
```