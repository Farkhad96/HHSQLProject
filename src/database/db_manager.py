"""Модуль с классом DBManager для работы с данными в БД."""
import psycopg2
from typing import List, Tuple, Dict, Any


class DBManager:
    """Класс для управления данными в базе данных PostgreSQL."""

    def __init__(self, db_params: Dict[str, str]):
        """
        Инициализация менеджера базы данных.

        Args:
            db_params: Параметры подключения к БД
        """
        self.db_params = db_params

    def _get_connection(self):
        """Создает и возвращает подключение к базе данных."""
        return psycopg2.connect(**self.db_params)

    def get_companies_and_vacancies_count(self) -> List[Tuple[str, int]]:
        """
        Получает список всех компаний и количество вакансий у каждой компании.

        Returns:
            Список кортежей (название компании, количество вакансий)
        """
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT e.name, COUNT(v.vacancy_id) as vacancy_count
            FROM employers e
            LEFT JOIN vacancies v ON e.employer_id = v.employer_id
            GROUP BY e.employer_id, e.name
            ORDER BY vacancy_count DESC
        """)

        result = cursor.fetchall()
        cursor.close()
        conn.close()

        return result

    def get_all_vacancies(self) -> List[Tuple[str, str, int, int, str]]:
        """
        Получает список всех вакансий с указанием названия компании,
        названия вакансии, зарплаты и ссылки на вакансию.

        Returns:
            Список кортежей (название компании, название вакансии,
            зарплата от, зарплата до, ссылка на вакансию)
        """
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT 
                e.name as company_name,
                v.name as vacancy_name,
                v.salary_from,
                v.salary_to,
                v.alternate_url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id
            ORDER BY e.name, v.name
        """)

        result = cursor.fetchall()
        cursor.close()
        conn.close()

        return result

    def get_avg_salary(self) -> float:
        """
        Получает среднюю зарплату по вакансиям.
        Учитывает только вакансии с указанной зарплатой.
        Для расчета используется среднее между salary_from и salary_to.

        Returns:
            Средняя зарплата
        """
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("""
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
        """)

        result = cursor.fetchone()
        cursor.close()
        conn.close()

        return float(result[0]) if result[0] else 0.0

    def get_vacancies_with_higher_salary(self) -> List[Tuple[str, str, int, int, str]]:
        """
        Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям.

        Returns:
            Список кортежей (название компании, название вакансии,
            зарплата от, зарплата до, ссылка на вакансию)
        """
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("""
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
                END DESC
        """)

        result = cursor.fetchall()
        cursor.close()
        conn.close()

        return result

    def get_vacancies_with_keyword(self, keyword: str) -> List[Tuple[str, str, int, int, str]]:
        """
        Получает список всех вакансий, в названии которых содержатся переданные слова.

        Args:
            keyword: Ключевое слово для поиска

        Returns:
            Список кортежей (название компании, название вакансии,
            зарплата от, зарплата до, ссылка на вакансию)
        """
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT 
                e.name as company_name,
                v.name as vacancy_name,
                v.salary_from,
                v.salary_to,
                v.alternate_url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id
            WHERE LOWER(v.name) LIKE LOWER(%s)
            ORDER BY e.name, v.name
        """, (f'%{keyword}%',))

        result = cursor.fetchall()
        cursor.close()
        conn.close()

        return result

