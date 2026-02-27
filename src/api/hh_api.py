"""Модуль для работы с API hh.ru."""
import requests
from typing import List, Dict, Any


class HHApi:
    """Класс для работы с API hh.ru."""

    def __init__(self, base_url: str = 'https://api.hh.ru'):
        """
        Инициализация API клиента.

        Args:
            base_url: Базовый URL API hh.ru
        """
        self.base_url = base_url
        self.headers = {'User-Agent': 'HH-Vacancy-Parser/1.0'}

    def get_employer(self, employer_id: str) -> Dict[str, Any]:
        """
        Получение информации о работодателе.

        Args:
            employer_id: ID работодателя на hh.ru

        Returns:
            Словарь с информацией о работодателе
        """
        url = f'{self.base_url}/employers/{employer_id}'
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_vacancies(self, employer_id: str, page: int = 0, per_page: int = 100) -> Dict[str, Any]:
        """
        Получение вакансий работодателя.

        Args:
            employer_id: ID работодателя на hh.ru
            page: Номер страницы (по умолчанию 0)
            per_page: Количество вакансий на странице (по умолчанию 100)

        Returns:
            Словарь с вакансиями
        """
        url = f'{self.base_url}/vacancies'
        params = {
            'employer_id': employer_id,
            'page': page,
            'per_page': per_page,
            'only_with_salary': False
        }
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()

    def get_all_vacancies_for_employer(self, employer_id: str) -> List[Dict[str, Any]]:
        """
        Получение всех вакансий работодателя (со всех страниц).

        Args:
            employer_id: ID работодателя на hh.ru

        Returns:
            Список всех вакансий работодателя
        """
        all_vacancies = []
        page = 0

        while True:
            try:
                data = self.get_vacancies(employer_id, page=page)
                vacancies = data.get('items', [])

                if not vacancies:
                    break

                all_vacancies.extend(vacancies)

                # Проверяем, есть ли еще страницы
                if page >= data.get('pages', 1) - 1:
                    break

                page += 1
            except Exception as e:
                print(f"Ошибка при получении вакансий работодателя {employer_id} (страница {page}): {e}")
                break

        return all_vacancies

    def get_employers_and_vacancies(self, employer_ids: List[str]) -> Dict[str, Any]:
        """
        Получение информации о работодателях и их вакансиях.

        Args:
            employer_ids: Список ID работодателей

        Returns:
            Словарь с работодателями и их вакансиями
        """
        result = {
            'employers': [],
            'vacancies': []
        }

        for employer_id in employer_ids:
            try:
                # Получаем информацию о работодателе
                employer = self.get_employer(employer_id)
                result['employers'].append(employer)

                # Получаем все вакансии работодателя
                vacancies = self.get_all_vacancies_for_employer(employer_id)
                result['vacancies'].extend(vacancies)

                print(f"Получено данных о работодателе: {employer.get('name')} ({len(vacancies)} вакансий)")
            except Exception as e:
                print(f"Ошибка при получении данных о работодателе {employer_id}: {e}")

        return result

