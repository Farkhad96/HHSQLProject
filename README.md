# HH.ru Vacancy Database Project

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-12+-blue.svg)](https://www.postgresql.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Проект для получения данных о работодателях и вакансиях с сайта hh.ru через публичный API и сохранения их в базу данных PostgreSQL.

## 🚀 Основные возможности

- 📊 Получение данных о компаниях и вакансиях через API hh.ru
- 💾 Хранение данных в PostgreSQL с оптимизированной структурой
- 🔍 Поиск вакансий по различным критериям
- 📈 Анализ зарплат и статистика по вакансиям
- 🛠️ Удобный класс DBManager для работы с данными

## 📋 Требования

- Python 3.13+
- PostgreSQL 12+
- pip или Poetry

## ⚡ Быстрый старт

1. **Клонируйте репозиторий** (или используйте существующий проект)

2. **Установите зависимости:**
```bash
pip install -r requirements.txt
```

3. **Настройте переменные окружения:**
```bash
copy .env.example .env
```
Откройте `.env` и укажите параметры подключения к PostgreSQL.

4. **Запустите проект:**
```bash
python main.py
```

Подробные инструкции смотрите в [QUICKSTART.md](QUICKSTART.md)

## 📚 Документация

- [📖 Полная документация](DOCUMENTATION.md) - детальное описание всех компонентов
- [🚀 Быстрый старт](QUICKSTART.md) - пошаговое руководство
- [📝 Резюме проекта](PROJECT_SUMMARY.md) - краткий обзор реализации

## 🏗️ Структура проекта

```
HHSQLProject/
├── src/
│   ├── api/
│   │   └── hh_api.py              # Класс для работы с API hh.ru
│   └── database/
│       ├── database.py             # Создание БД и таблиц
│       └── db_manager.py           # Класс DBManager
├── tests/
│   └── test_main.py                # Unit-тесты
├── main.py                         # Основной файл запуска
├── config.py                       # Конфигурация проекта
├── examples.py                     # Примеры использования
└── requirements.txt                # Зависимости
```

## 💡 Класс DBManager

Класс `DBManager` предоставляет следующие методы:

| Метод | Описание |
|-------|----------|
| `get_companies_and_vacancies_count()` | Список компаний и количество вакансий |
| `get_all_vacancies()` | Все вакансии с зарплатами и ссылками |
| `get_avg_salary()` | Средняя зарплата по вакансиям |
| `get_vacancies_with_higher_salary()` | Вакансии с зарплатой выше средней |
| `get_vacancies_with_keyword(keyword)` | Поиск вакансий по ключевому слову |

## 📊 База данных

Проект использует две основные таблицы:

- **employers** - информация о работодателях
- **vacancies** - информация о вакансиях

Схема базы данных доступна в файле [database_schema.sql](database_schema.sql)

## 🔧 Примеры использования

```python
from config import Config
from src.database.db_manager import DBManager

# Создаем экземпляр DBManager
db_manager = DBManager(Config.get_db_params())

# Получаем список компаний
companies = db_manager.get_companies_and_vacancies_count()
for company, count in companies:
    print(f"{company}: {count} вакансий")

# Поиск вакансий по ключевому слову
python_jobs = db_manager.get_vacancies_with_keyword('python')
```

Больше примеров в файле [examples.py](examples.py)

## 🧪 Тестирование

Запуск тестов:
```bash
pytest tests/
```

## 📦 Технологии

- **Python** - основной язык программирования
- **PostgreSQL** - реляционная база данных
- **psycopg2** - адаптер PostgreSQL для Python
- **requests** - HTTP-библиотека для работы с API
- **python-dotenv** - управление переменными окружения

## 📝 Лицензия

Проект распространяется под лицензией MIT. См. файл [LICENSE](LICENSE) для деталей.

## 👤 Автор

**Farkhad Zainullin**
- Email: madflyzero@gmail.com

## 🤝 Вклад

Приветствуются pull requests. Для серьезных изменений, пожалуйста, сначала откройте issue для обсуждения.

## ⭐ Поддержка

Если проект был полезен, поставьте звезду ⭐

