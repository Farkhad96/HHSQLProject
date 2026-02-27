# Быстрый старт

## Шаг 1: Установка PostgreSQL

Скачайте и установите PostgreSQL с официального сайта: https://www.postgresql.org/download/

Во время установки запомните пароль для пользователя `postgres`.

## Шаг 2: Установка зависимостей Python

```bash
pip install -r requirements.txt
```

## Шаг 3: Настройка переменных окружения

Создайте файл `.env` на основе `.env.example`:

```bash
copy .env.example .env
```

Откройте `.env` и укажите ваши параметры подключения к PostgreSQL:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=hh_vacancies
DB_USER=postgres
DB_PASSWORD=ваш_пароль_от_postgres
```

## Шаг 4: Запуск проекта

```bash
python main.py
```

Скрипт автоматически:
1. Создаст базу данных `hh_vacancies`
2. Создаст необходимые таблицы
3. Получит данные из API hh.ru по выбранным компаниям
4. Заполнит базу данных
5. Покажет примеры работы с данными

## Шаг 5: Просмотр результатов

После успешного выполнения вы увидите:
- Список компаний и количество вакансий
- Среднюю зарплату по вакансиям
- Примеры вакансий
- Вакансии с зарплатой выше средней
- Результаты поиска по ключевым словам

## Дополнительные команды

### Запуск примеров использования

```bash
python examples.py
```

### Подключение к базе данных через psql

```bash
psql -U postgres -d hh_vacancies
```

### Выполнение SQL-запросов

```sql
-- Посмотреть все компании
SELECT * FROM employers;

-- Посмотреть все вакансии
SELECT * FROM vacancies;

-- Вакансии с наибольшей зарплатой
SELECT e.name, v.name, v.salary_from, v.salary_to
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id
WHERE v.salary_from IS NOT NULL
ORDER BY v.salary_from DESC
LIMIT 10;
```

## Настройка списка компаний

Откройте файл `config.py` и измените список `COMPANIES`:

```python
COMPANIES = [
    {'id': '1740', 'name': 'Яндекс'},
    {'id': '3529', 'name': 'СБЕР'},
    # Добавьте свои компании...
]
```

Чтобы найти ID компании:
1. Откройте страницу компании на hh.ru
2. ID будет в URL, например: `https://hh.ru/employer/1740` → ID = `1740`

## Устранение проблем

### PostgreSQL не запускается

**Windows:**
```bash
# Проверить статус службы
services.msc

# Найти "PostgreSQL" и запустить
```

### Ошибка подключения к базе данных

Проверьте:
1. PostgreSQL запущен
2. Правильность данных в `.env`
3. Доступность порта 5432

### Слишком много запросов к API (429 ошибка)

API hh.ru имеет ограничения. Подождите несколько минут перед повторным запуском.

## Полезные ссылки

- [Документация API hh.ru](https://github.com/hhru/api)
- [Документация PostgreSQL](https://www.postgresql.org/docs/)
- [Документация psycopg2](https://www.psycopg.org/docs/)

## Готово!

Теперь вы можете использовать класс `DBManager` для работы с данными о вакансиях.

Подробную документацию смотрите в файле `DOCUMENTATION.md`.

