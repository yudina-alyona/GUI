# Запрос для Tab1: выводит структуру всей базы данных (все таблицы, индексы и т.д.)
QUERY_TAB1 = "SELECT type, name, tbl_name, sql FROM sqlite_master"

# Запрос для Tab2 (кнопка bt1): выводит только имена объектов
QUERY_TAB2 = "SELECT name, type FROM sqlite_master ORDER BY type, name"

# Запрос для Tab4 (кнопка bt2): выводит количество объектов каждого типа
QUERY_TAB4 = (
    "SELECT type AS 'Тип объекта', COUNT(*) AS 'Количество' "
    "FROM sqlite_master GROUP BY type ORDER BY type"
)

# Запрос для Tab5 (кнопка bt3): список пользовательских таблиц и их SQL-код создания
QUERY_TAB5 = (
    "SELECT name AS 'Имя таблицы', sql AS 'SQL-запрос создания' "
    "FROM sqlite_master "
    "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
)