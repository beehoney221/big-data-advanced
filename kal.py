from datetime import date
from src.fill_dm_table import (
    init_postgres_schema,
    init_mysql_schema,
    setup_postgres_dwh,
    setup_mysql_dwh,
    create_dim_tables,
    fill_dm_table,
    load_to_mysql_dm
)

if __name__ == "__main__":
    start_date = date(2025, 1, 1)
    end_date = date(2025, 12, 31)

    print("Инициализация схем...")
    init_postgres_schema()
    init_mysql_schema()

    print("Настройка DWH в PostgreSQL...")
    setup_postgres_dwh()  # <-- Должно выполнить fn_dm_data_load.sql

    print("Настройка DWH в MySQL...")
    setup_mysql_dwh()

    print("Создание справочников...")
    create_dim_tables()

    print("Загрузка данных в DM-таблицу...")
    fill_dm_table(start_date, end_date)  # <-- Теперь вызов должен пройти

    print("Перенос данных в MySQL...")
    load_to_mysql_dm(start_date, end_date)

    print("DWH-процесс завершён успешно.")