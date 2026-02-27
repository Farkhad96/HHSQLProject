"""Конфигурация проекта."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Класс для хранения конфигурации проекта."""

    # Настройки базы данных
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'hh_vacancies')
    DB_USER = os.getenv('DB_USER', 'postgres')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')

    # API HH.ru
    HH_API_URL = 'https://api.hh.ru'

    # Список компаний (employer_id с hh.ru)
    COMPANIES = [
        {'id': '1740', 'name': 'Яндекс'},
        {'id': '3529', 'name': 'СБЕР'},
        {'id': '78638', 'name': 'Тинькoff'},
        {'id': '2180', 'name': 'Ozon'},
        {'id': '64174', 'name': 'VK'},
        {'id': '3776', 'name': 'МТС'},
        {'id': '3127', 'name': 'Wildberries'},
        {'id': '4934', 'name': 'Kaspersky Lab'},
        {'id': '39305', 'name': 'Авито'},
        {'id': '15478', 'name': 'VK (Mail.Ru Group)'},
    ]

    @classmethod
    def get_db_params(cls) -> dict:
        """Возвращает параметры подключения к базе данных."""
        return {
            'host': cls.DB_HOST,
            'port': cls.DB_PORT,
            'database': cls.DB_NAME,
            'user': cls.DB_USER,
            'password': cls.DB_PASSWORD
        }

