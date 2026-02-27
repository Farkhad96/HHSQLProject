# Резюме проекта HH.ru Vacancy Database

## Выполненные задачи

### ✅ 1. Получение данных из API hh.ru

**Файл:** `src/api/hh_api.py`

Создан класс `HHApi` с методами:
- `get_employer(employer_id)` - получение информации о работодателе
- `get_vacancies(employer_id, page, per_page)` - получение вакансий по страницам
- `get_all_vacancies_for_employer(employer_id)` - получение всех вакансий работодателя
- `get_employers_and_vacancies(employer_ids)` - получение данных о всех работодателях

Используется библиотека `requests` для работы с публичным API hh.ru.

### ✅ 2. Выбор компаний

**Файл:** `config.py`

Выбрано 10 крупных российских компаний:
1. Яндекс (ID: 1740)
2. СБЕР (ID: 3529)
3. Тинькoff (ID: 78638)
4. Ozon (ID: 2180)
5. VK (ID: 64174)
6. МТС (ID: 3776)
7. Wildberries (ID: 3127)
8. Kaspersky Lab (ID: 4934)
9. Авито (ID: 39305)
10. VK (Mail.Ru Group) (ID: 15478)

### ✅ 3. Проектирование таблиц PostgreSQL

**Файл:** `src/database/database.py`

Созданы две таблицы:

**Таблица `employers`:**
- `employer_id` - первичный ключ
- `name` - название компании
- `url`, `alternate_url`, `vacancies_url` - ссылки
- `open_vacancies` - количество открытых вакансий
- `description` - описание компании
- `area` - регион

**Таблица `vacancies`:**
- `vacancy_id` - первичный ключ
- `employer_id` - внешний ключ на employers
- `name` - название вакансии
- `url`, `alternate_url` - ссылки
- `salary_from`, `salary_to`, `salary_currency` - зарплата
- `area` - регион
- `published_at` - дата публикации
- `requirement`, `responsibility` - требования и обязанности
- `employment`, `experience` - тип занятости и опыт

Используется библиотека `psycopg2` для работы с PostgreSQL.

### ✅ 4. Заполнение базы данных

**Файл:** `src/database/database.py`

Функции:
- `create_database(db_params)` - создание базы данных
- `create_tables(db_params)` - создание таблиц с индексами
- `insert_data(db_params, employers, vacancies)` - заполнение таблиц данными

Реализовано:
- Создание индексов для оптимизации запросов
- Обработка конфликтов при вставке (ON CONFLICT DO UPDATE)
- Корректная обработка связей между таблицами (FOREIGN KEY)

### ✅ 5. Класс DBManager

**Файл:** `src/database/db_manager.py`

Создан класс `DBManager` со всеми требуемыми методами:

#### 1. `get_companies_and_vacancies_count()`
Возвращает список компаний и количество вакансий у каждой.

**SQL запрос:**
```sql
SELECT e.name, COUNT(v.vacancy_id) as vacancy_count
FROM employers e
LEFT JOIN vacancies v ON e.employer_id = v.employer_id
GROUP BY e.employer_id, e.name
ORDER BY vacancy_count DESC
```

#### 2. `get_all_vacancies()`
Возвращает все вакансии с указанием компании, названия, зарплаты и ссылки.

**SQL запрос:**
```sql
SELECT e.name, v.name, v.salary_from, v.salary_to, v.alternate_url
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id
ORDER BY e.name, v.name
```

#### 3. `get_avg_salary()`
Вычисляет среднюю зарплату по всем вакансиям.

**SQL запрос:**
```sql
SELECT AVG(
    CASE 
        WHEN salary_from IS NOT NULL AND salary_to IS NOT NULL 
            THEN (salary_from + salary_to) / 2.0
        WHEN salary_from IS NOT NULL THEN salary_from
        WHEN salary_to IS NOT NULL THEN salary_to
        ELSE NULL
    END
) FROM vacancies
WHERE salary_from IS NOT NULL OR salary_to IS NOT NULL
```

#### 4. `get_vacancies_with_higher_salary()`
Возвращает вакансии с зарплатой выше средней.

**SQL запрос:** Использует CTE (Common Table Expression) для вычисления средней зарплаты и сравнения.

#### 5. `get_vacancies_with_keyword(keyword)`
Ищет вакансии по ключевому слову в названии.

**SQL запрос:**
```sql
SELECT e.name, v.name, v.salary_from, v.salary_to, v.alternate_url
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id
WHERE LOWER(v.name) LIKE LOWER('%keyword%')
```

Все методы используют библиотеку `psycopg2`.

## Дополнительные файлы

### Основной файл
- **`main.py`** - точка входа в приложение, демонстрация работы всех компонентов

### Документация
- **`README.md`** - краткое описание проекта
- **`DOCUMENTATION.md`** - полная документация
- **`QUICKSTART.md`** - руководство по быстрому старту

### Конфигурация
- **`config.py`** - настройки проекта (компании, БД)
- **`.env.example`** - пример файла с переменными окружения
- **`requirements.txt`** - зависимости проекта
- **`pyproject.toml`** - конфигурация Poetry

### Дополнительно
- **`examples.py`** - примеры использования DBManager
- **`database_schema.sql`** - SQL схема базы данных
- **`tests/test_main.py`** - unit-тесты
- **`.gitignore`** - исключения для git

## Структура проекта

```
HHSQLProject/
├── src/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── hh_api.py              # Класс для работы с API hh.ru
│   └── database/
│       ├── __init__.py
│       ├── database.py             # Создание БД и таблиц
│       └── db_manager.py           # Класс DBManager
├── tests/
│   ├── __init__.py
│   └── test_main.py                # Unit-тесты
├── config.py                       # Конфигурация (компании, БД)
├── main.py                         # Основной файл
├── examples.py                     # Примеры использования
├── database_schema.sql             # SQL схема
├── requirements.txt                # Зависимости
├── pyproject.toml                  # Poetry конфигурация
├── .env.example                    # Пример переменных окружения
├── .gitignore                      # Git исключения
├── README.md                       # Краткое описание
├── DOCUMENTATION.md                # Полная документация
├── QUICKSTART.md                   # Быстрый старт
└── LICENSE                         # Лицензия
```

## Технологии

- **Python 3.13+**
- **PostgreSQL** - реляционная база данных
- **psycopg2** - адаптер PostgreSQL для Python
- **requests** - HTTP-библиотека для работы с API
- **python-dotenv** - управление переменными окружения
- **pytest** - фреймворк для тестирования

## Как использовать

1. Установите PostgreSQL
2. Установите зависимости: `pip install -r requirements.txt`
3. Создайте файл `.env` на основе `.env.example`
4. Запустите: `python main.py`

Подробные инструкции в файле `QUICKSTART.md`.

## Соответствие требованиям

| Требование | Статус | Реализация |
|------------|--------|------------|
| Получение данных из API hh.ru | ✅ | `src/api/hh_api.py` |
| Использование библиотеки requests | ✅ | Используется в HHApi |
| Выбор 10+ компаний | ✅ | 10 компаний в `config.py` |
| Проектирование таблиц PostgreSQL | ✅ | Таблицы employers и vacancies |
| Использование библиотеки psycopg2 | ✅ | Используется во всех операциях с БД |
| Заполнение таблиц данными | ✅ | `src/database/database.py::insert_data()` |
| Класс DBManager | ✅ | `src/database/db_manager.py` |
| get_companies_and_vacancies_count() | ✅ | Реализован |
| get_all_vacancies() | ✅ | Реализован |
| get_avg_salary() | ✅ | Реализован |
| get_vacancies_with_higher_salary() | ✅ | Реализован |
| get_vacancies_with_keyword() | ✅ | Реализован |

## Примечания

- Все SQL-запросы оптимизированы с использованием индексов
- Код документирован с помощью docstrings
- Реализована обработка ошибок
- Созданы unit-тесты
- Проект готов к использованию и расширению

---

**Автор:** Farkhad_Zainullin  
**Дата:** Февраль 2026

