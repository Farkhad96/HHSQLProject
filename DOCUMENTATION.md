# Документация проекта HH.ru Vacancy Database

## Описание

Проект для получения данных о работодателях и вакансиях с сайта hh.ru через публичный API и сохранения их в базу данных PostgreSQL.

## Структура проекта

```
HHSQLProject/
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   └── hh_api.py          # Класс для работы с API hh.ru
│   └── database/
│       ├── __init__.py
│       ├── database.py         # Функции для создания БД и таблиц
│       └── db_manager.py       # Класс DBManager для работы с данными
├── config.py                   # Конфигурация проекта
├── main.py                     # Основной файл для запуска
├── examples.py                 # Примеры использования
├── database_schema.sql         # SQL схема базы данных
├── requirements.txt            # Зависимости проекта
├── pyproject.toml              # Конфигурация Poetry
├── .env.example                # Пример файла с переменными окружения
├── .gitignore
└── README.md
```

## Установка и настройка

### 1. Требования

- Python 3.13+
- PostgreSQL 12+

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

или с использованием Poetry:

```bash
poetry install
```

### 3. Настройка базы данных

1. Установите PostgreSQL
2. Создайте пользователя и пароль для доступа к БД
3. Скопируйте `.env.example` в `.env` и заполните своими данными:

```bash
cp .env.example .env
```

Пример `.env`:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=hh_vacancies
DB_USER=postgres
DB_PASSWORD=your_password
```

### 4. Запуск проекта

Запустите основной скрипт:

```bash
python main.py
```

Скрипт выполнит следующие действия:
1. Создаст базу данных (если её нет)
2. Создаст таблицы
3. Получит данные из API hh.ru
4. Заполнит таблицы данными
5. Продемонстрирует работу класса DBManager

## Классы и модули

### HHApi (src/api/hh_api.py)

Класс для работы с публичным API hh.ru.

**Методы:**

- `get_employer(employer_id)` - получение информации о работодателе
- `get_vacancies(employer_id, page, per_page)` - получение вакансий работодателя
- `get_all_vacancies_for_employer(employer_id)` - получение всех вакансий работодателя
- `get_employers_and_vacancies(employer_ids)` - получение данных о всех работодателях и их вакансиях

**Пример использования:**

```python
from src.api.hh_api import HHApi

api = HHApi()
employer = api.get_employer('1740')  # Яндекс
vacancies = api.get_all_vacancies_for_employer('1740')
```

### DBManager (src/database/db_manager.py)

Класс для управления данными в базе данных PostgreSQL.

**Методы:**

#### 1. `get_companies_and_vacancies_count()`

Получает список всех компаний и количество вакансий у каждой компании.

**Возвращает:** `List[Tuple[str, int]]` - список кортежей (название компании, количество вакансий)

**Пример:**
```python
from src.database.db_manager import DBManager
from config import Config

db_manager = DBManager(Config.get_db_params())
companies = db_manager.get_companies_and_vacancies_count()

for company_name, vacancy_count in companies:
    print(f"{company_name}: {vacancy_count} вакансий")
```

#### 2. `get_all_vacancies()`

Получает список всех вакансий с указанием названия компании, названия вакансии, зарплаты и ссылки на вакансию.

**Возвращает:** `List[Tuple[str, str, int, int, str]]` - список кортежей (название компании, название вакансии, зарплата от, зарплата до, ссылка)

**Пример:**
```python
vacancies = db_manager.get_all_vacancies()

for company, vacancy, salary_from, salary_to, url in vacancies:
    print(f"{company}: {vacancy}")
    if salary_from and salary_to:
        print(f"Зарплата: {salary_from} - {salary_to} руб.")
```

#### 3. `get_avg_salary()`

Получает среднюю зарплату по вакансиям.

**Возвращает:** `float` - средняя зарплата

**Пример:**
```python
avg_salary = db_manager.get_avg_salary()
print(f"Средняя зарплата: {avg_salary:,.2f} руб.")
```

#### 4. `get_vacancies_with_higher_salary()`

Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям.

**Возвращает:** `List[Tuple[str, str, int, int, str]]` - список кортежей (название компании, название вакансии, зарплата от, зарплата до, ссылка)

**Пример:**
```python
high_salary_vacancies = db_manager.get_vacancies_with_higher_salary()
print(f"Найдено {len(high_salary_vacancies)} вакансий с зарплатой выше средней")
```

#### 5. `get_vacancies_with_keyword(keyword)`

Получает список всех вакансий, в названии которых содержатся переданные слова.

**Параметры:**
- `keyword` (str) - ключевое слово для поиска

**Возвращает:** `List[Tuple[str, str, int, int, str]]` - список кортежей (название компании, название вакансии, зарплата от, зарплата до, ссылка)

**Пример:**
```python
python_vacancies = db_manager.get_vacancies_with_keyword('python')

for company, vacancy, salary_from, salary_to, url in python_vacancies:
    print(f"{company}: {vacancy}")
```

## Структура базы данных

### Таблица `employers`

Хранит информацию о работодателях.

| Поле           | Тип          | Описание                          |
|----------------|--------------|-----------------------------------|
| employer_id    | VARCHAR(50)  | ID работодателя (PRIMARY KEY)     |
| name           | VARCHAR(255) | Название компании                 |
| url            | TEXT         | URL API работодателя              |
| alternate_url  | TEXT         | URL страницы работодателя на hh.ru|
| vacancies_url  | TEXT         | URL вакансий работодателя         |
| open_vacancies | INTEGER      | Количество открытых вакансий      |
| description    | TEXT         | Описание компании                 |
| area           | VARCHAR(255) | Город/регион                      |

### Таблица `vacancies`

Хранит информацию о вакансиях.

| Поле            | Тип          | Описание                          |
|-----------------|--------------|-----------------------------------|
| vacancy_id      | VARCHAR(50)  | ID вакансии (PRIMARY KEY)         |
| employer_id     | VARCHAR(50)  | ID работодателя (FOREIGN KEY)     |
| name            | VARCHAR(500) | Название вакансии                 |
| url             | TEXT         | URL API вакансии                  |
| alternate_url   | TEXT         | URL страницы вакансии на hh.ru    |
| salary_from     | INTEGER      | Зарплата от                       |
| salary_to       | INTEGER      | Зарплата до                       |
| salary_currency | VARCHAR(10)  | Валюта зарплаты                   |
| area            | VARCHAR(255) | Город/регион                      |
| published_at    | TIMESTAMP    | Дата публикации                   |
| requirement     | TEXT         | Требования                        |
| responsibility  | TEXT         | Обязанности                       |
| employment      | VARCHAR(100) | Тип занятости                     |
| experience      | VARCHAR(100) | Требуемый опыт                    |

## Настройка компаний

Список компаний для получения данных настраивается в файле `config.py`:

```python
COMPANIES = [
    {'id': '1740', 'name': 'Яндекс'},
    {'id': '3529', 'name': 'СБЕР'},
    {'id': '78638', 'name': 'Тинькoff'},
    # ... добавьте свои компании
]
```

Для поиска ID компании на hh.ru:
1. Откройте страницу компании на hh.ru
2. ID компании будет в URL: `https://hh.ru/employer/1740` (1740 - это ID)

## Примеры использования

Запустите файл с примерами:

```bash
python examples.py
```

## Возможные ошибки и решения

### Ошибка подключения к БД

**Проблема:** `psycopg2.OperationalError: connection failed`

**Решение:**
1. Проверьте, что PostgreSQL запущен
2. Проверьте параметры подключения в `.env`
3. Убедитесь, что пользователь имеет права на создание БД

### Ошибка при получении данных из API

**Проблема:** `requests.exceptions.HTTPError: 429`

**Решение:** Это означает превышение лимита запросов к API. Подождите некоторое время перед повторным запуском.

### База данных уже существует

**Проблема:** `database already exists`

**Решение:** Это нормально. Скрипт продолжит работу с существующей БД.

## Лицензия

См. файл LICENSE.

## Автор

Farkhad_Zainullin (madflyzero@gmail.com)

