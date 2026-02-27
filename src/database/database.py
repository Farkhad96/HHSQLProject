"""Модуль для создания и управления структурой базы данных."""
import psycopg2
from typing import Dict


def create_database(db_params: Dict[str, str]) -> None:
    """
    Создает базу данных, если она не существует.

    Args:
        db_params: Параметры подключения к БД
    """
    # Подключаемся к PostgreSQL без указания конкретной БД
    conn_params = db_params.copy()
    db_name = conn_params.pop('database')
    conn_params['database'] = 'postgres'

    try:
        conn = psycopg2.connect(**conn_params)
        conn.autocommit = True
        cursor = conn.cursor()

        # Проверяем, существует ли БД
        cursor.execute(
            "SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s",
            (db_name,)
        )
        exists = cursor.fetchone()

        if not exists:
            cursor.execute(f'CREATE DATABASE {db_name}')
            print(f"База данных '{db_name}' создана успешно.")
        else:
            print(f"База данных '{db_name}' уже существует.")

        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Ошибка при создании базы данных: {e}")
        raise


def create_tables(db_params: Dict[str, str]) -> None:
    """
    Создает таблицы в базе данных.

    Args:
        db_params: Параметры подключения к БД
    """
    try:
        conn = psycopg2.connect(**db_params)
        cursor = conn.cursor()

        # Удаляем существующие таблицы (для чистого запуска)
        cursor.execute("DROP TABLE IF EXISTS vacancies CASCADE")
        cursor.execute("DROP TABLE IF EXISTS employers CASCADE")

        # Создаем таблицу работодателей
        cursor.execute("""
            CREATE TABLE employers (
                employer_id VARCHAR(50) PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                url TEXT,
                alternate_url TEXT,
                vacancies_url TEXT,
                open_vacancies INTEGER DEFAULT 0,
                description TEXT,
                area VARCHAR(255)
            )
        """)

        # Создаем таблицу вакансий
        cursor.execute("""
            CREATE TABLE vacancies (
                vacancy_id VARCHAR(50) PRIMARY KEY,
                employer_id VARCHAR(50) REFERENCES employers(employer_id) ON DELETE CASCADE,
                name VARCHAR(500) NOT NULL,
                url TEXT,
                alternate_url TEXT,
                salary_from INTEGER,
                salary_to INTEGER,
                salary_currency VARCHAR(10),
                area VARCHAR(255),
                published_at TIMESTAMP,
                requirement TEXT,
                responsibility TEXT,
                employment VARCHAR(100),
                experience VARCHAR(100)
            )
        """)

        # Создаем индексы для ускорения поиска
        cursor.execute("""
            CREATE INDEX idx_vacancies_employer_id ON vacancies(employer_id)
        """)
        cursor.execute("""
            CREATE INDEX idx_vacancies_name ON vacancies(name)
        """)
        cursor.execute("""
            CREATE INDEX idx_vacancies_salary_from ON vacancies(salary_from)
        """)

        conn.commit()
        cursor.close()
        conn.close()

        print("Таблицы созданы успешно.")
    except Exception as e:
        print(f"Ошибка при создании таблиц: {e}")
        raise


def insert_data(db_params: Dict[str, str], employers: list, vacancies: list) -> None:
    """
    Заполняет таблицы данными о работодателях и вакансиях.

    Args:
        db_params: Параметры подключения к БД
        employers: Список работодателей
        vacancies: Список вакансий
    """
    try:
        conn = psycopg2.connect(**db_params)
        cursor = conn.cursor()

        # Вставляем работодателей
        for employer in employers:
            cursor.execute("""
                INSERT INTO employers (
                    employer_id, name, url, alternate_url, 
                    vacancies_url, open_vacancies, description, area
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (employer_id) DO UPDATE SET
                    name = EXCLUDED.name,
                    url = EXCLUDED.url,
                    alternate_url = EXCLUDED.alternate_url,
                    vacancies_url = EXCLUDED.vacancies_url,
                    open_vacancies = EXCLUDED.open_vacancies,
                    description = EXCLUDED.description,
                    area = EXCLUDED.area
            """, (
                employer.get('id'),
                employer.get('name'),
                employer.get('url'),
                employer.get('alternate_url'),
                employer.get('vacancies_url'),
                employer.get('open_vacancies', 0),
                employer.get('description'),
                employer.get('area', {}).get('name') if employer.get('area') else None
            ))

        print(f"Вставлено работодателей: {len(employers)}")

        # Вставляем вакансии
        inserted_count = 0
        for vacancy in vacancies:
            try:
                salary = vacancy.get('salary')
                salary_from = None
                salary_to = None
                salary_currency = None

                if salary:
                    salary_from = salary.get('from')
                    salary_to = salary.get('to')
                    salary_currency = salary.get('currency')

                cursor.execute("""
                    INSERT INTO vacancies (
                        vacancy_id, employer_id, name, url, alternate_url,
                        salary_from, salary_to, salary_currency, area,
                        published_at, requirement, responsibility,
                        employment, experience
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (vacancy_id) DO UPDATE SET
                        name = EXCLUDED.name,
                        url = EXCLUDED.url,
                        alternate_url = EXCLUDED.alternate_url,
                        salary_from = EXCLUDED.salary_from,
                        salary_to = EXCLUDED.salary_to,
                        salary_currency = EXCLUDED.salary_currency,
                        area = EXCLUDED.area,
                        published_at = EXCLUDED.published_at,
                        requirement = EXCLUDED.requirement,
                        responsibility = EXCLUDED.responsibility,
                        employment = EXCLUDED.employment,
                        experience = EXCLUDED.experience
                """, (
                    vacancy.get('id'),
                    vacancy.get('employer', {}).get('id'),
                    vacancy.get('name'),
                    vacancy.get('url'),
                    vacancy.get('alternate_url'),
                    salary_from,
                    salary_to,
                    salary_currency,
                    vacancy.get('area', {}).get('name') if vacancy.get('area') else None,
                    vacancy.get('published_at'),
                    vacancy.get('snippet', {}).get('requirement') if vacancy.get('snippet') else None,
                    vacancy.get('snippet', {}).get('responsibility') if vacancy.get('snippet') else None,
                    vacancy.get('employment', {}).get('name') if vacancy.get('employment') else None,
                    vacancy.get('experience', {}).get('name') if vacancy.get('experience') else None
                ))
                inserted_count += 1
            except Exception as e:
                print(f"Ошибка при вставке вакансии {vacancy.get('id')}: {e}")

        print(f"Вставлено вакансий: {inserted_count}")

        conn.commit()
        cursor.close()
        conn.close()

        print("Данные успешно загружены в базу данных.")
    except Exception as e:
        print(f"Ошибка при вставке данных: {e}")
        raise

