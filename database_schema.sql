-- Создание базы данных
CREATE DATABASE hh_vacancies;

-- Подключение к базе данных
\c hh_vacancies;

-- Удаление существующих таблиц (если есть)
DROP TABLE IF EXISTS vacancies CASCADE;
DROP TABLE IF EXISTS employers CASCADE;

-- Создание таблицы работодателей
CREATE TABLE employers (
    employer_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    url TEXT,
    alternate_url TEXT,
    vacancies_url TEXT,
    open_vacancies INTEGER DEFAULT 0,
    description TEXT,
    area VARCHAR(255)
);

-- Создание таблицы вакансий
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
);

-- Создание индексов для ускорения поиска
CREATE INDEX idx_vacancies_employer_id ON vacancies(employer_id);
CREATE INDEX idx_vacancies_name ON vacancies(name);
CREATE INDEX idx_vacancies_salary_from ON vacancies(salary_from);

-- Примеры запросов для работы с данными

-- 1. Получить список всех компаний и количество вакансий у каждой компании
SELECT e.name, COUNT(v.vacancy_id) as vacancy_count
FROM employers e
LEFT JOIN vacancies v ON e.employer_id = v.employer_id
GROUP BY e.employer_id, e.name
ORDER BY vacancy_count DESC;

-- 2. Получить список всех вакансий с указанием названия компании, названия вакансии и зарплаты
SELECT
    e.name as company_name,
    v.name as vacancy_name,
    v.salary_from,
    v.salary_to,
    v.alternate_url
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id
ORDER BY e.name, v.name;

-- 3. Получить среднюю зарплату по вакансиям
SELECT AVG(
    CASE
        WHEN salary_from IS NOT NULL AND salary_to IS NOT NULL
            THEN (salary_from + salary_to) / 2.0
        WHEN salary_from IS NOT NULL
            THEN salary_from
        WHEN salary_to IS NOT NULL
            THEN salary_to
        ELSE NULL
    END
) as avg_salary
FROM vacancies
WHERE salary_from IS NOT NULL OR salary_to IS NOT NULL;

-- 4. Получить список всех вакансий с зарплатой выше средней
WITH avg_salary_cte AS (
    SELECT AVG(
        CASE
            WHEN salary_from IS NOT NULL AND salary_to IS NOT NULL
                THEN (salary_from + salary_to) / 2.0
            WHEN salary_from IS NOT NULL
                THEN salary_from
            WHEN salary_to IS NOT NULL
                THEN salary_to
            ELSE NULL
        END
    ) as avg_salary
    FROM vacancies
    WHERE salary_from IS NOT NULL OR salary_to IS NOT NULL
)
SELECT
    e.name as company_name,
    v.name as vacancy_name,
    v.salary_from,
    v.salary_to,
    v.alternate_url
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id
CROSS JOIN avg_salary_cte
WHERE (
    CASE
        WHEN v.salary_from IS NOT NULL AND v.salary_to IS NOT NULL
            THEN (v.salary_from + v.salary_to) / 2.0
        WHEN v.salary_from IS NOT NULL
            THEN v.salary_from
        WHEN v.salary_to IS NOT NULL
            THEN v.salary_to
        ELSE NULL
    END
) > avg_salary_cte.avg_salary
ORDER BY
    CASE
        WHEN v.salary_from IS NOT NULL AND v.salary_to IS NOT NULL
            THEN (v.salary_from + v.salary_to) / 2.0
        WHEN v.salary_from IS NOT NULL
            THEN v.salary_from
        WHEN v.salary_to IS NOT NULL
            THEN v.salary_to
    END DESC;

-- 5. Получить список всех вакансий с ключевым словом (например, 'python')
SELECT
    e.name as company_name,
    v.name as vacancy_name,
    v.salary_from,
    v.salary_to,
    v.alternate_url
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id
WHERE LOWER(v.name) LIKE LOWER('%python%')
ORDER BY e.name, v.name;

