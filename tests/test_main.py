"""Тесты для проекта HH.ru Vacancy Database."""
import pytest
from unittest.mock import Mock, patch
from src.api.hh_api import HHApi
from src.database.db_manager import DBManager


class TestHHApi:
    """Тесты для класса HHApi."""

    def test_init(self):
        """Тест инициализации HHApi."""
        api = HHApi()
        assert api.base_url == 'https://api.hh.ru'
        assert 'User-Agent' in api.headers

    @patch('src.api.hh_api.requests.get')
    def test_get_employer(self, mock_get):
        """Тест получения информации о работодателе."""
        # Подготовка
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': '1740',
            'name': 'Яндекс',
            'url': 'https://api.hh.ru/employers/1740'
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        # Выполнение
        api = HHApi()
        result = api.get_employer('1740')

        # Проверка
        assert result['id'] == '1740'
        assert result['name'] == 'Яндекс'
        mock_get.assert_called_once()

    @patch('src.api.hh_api.requests.get')
    def test_get_vacancies(self, mock_get):
        """Тест получения вакансий."""
        # Подготовка
        mock_response = Mock()
        mock_response.json.return_value = {
            'items': [
                {'id': '1', 'name': 'Python Developer'},
                {'id': '2', 'name': 'Java Developer'}
            ],
            'pages': 1
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        # Выполнение
        api = HHApi()
        result = api.get_vacancies('1740')

        # Проверка
        assert 'items' in result
        assert len(result['items']) == 2
        mock_get.assert_called_once()


class TestDBManager:
    """Тесты для класса DBManager."""

    @pytest.fixture
    def db_params(self):
        """Параметры подключения к тестовой БД."""
        return {
            'host': 'localhost',
            'port': '5432',
            'database': 'test_db',
            'user': 'postgres',
            'password': 'password'
        }

    def test_init(self, db_params):
        """Тест инициализации DBManager."""
        db_manager = DBManager(db_params)
        assert db_manager.db_params == db_params

    @patch('src.database.db_manager.psycopg2.connect')
    def test_get_companies_and_vacancies_count(self, mock_connect, db_params):
        """Тест получения списка компаний и количества вакансий."""
        # Подготовка
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = [
            ('Яндекс', 100),
            ('СБЕР', 50)
        ]
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        # Выполнение
        db_manager = DBManager(db_params)
        result = db_manager.get_companies_and_vacancies_count()

        # Проверка
        assert len(result) == 2
        assert result[0] == ('Яндекс', 100)
        assert result[1] == ('СБЕР', 50)

    @patch('src.database.db_manager.psycopg2.connect')
    def test_get_avg_salary(self, mock_connect, db_params):
        """Тест получения средней зарплаты."""
        # Подготовка
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = (150000.0,)
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        # Выполнение
        db_manager = DBManager(db_params)
        result = db_manager.get_avg_salary()

        # Проверка
        assert result == 150000.0

    @patch('src.database.db_manager.psycopg2.connect')
    def test_get_vacancies_with_keyword(self, mock_connect, db_params):
        """Тест поиска вакансий по ключевому слову."""
        # Подготовка
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = [
            ('Яндекс', 'Python Developer', 150000, 200000, 'https://hh.ru/vacancy/1'),
            ('СБЕР', 'Senior Python Developer', 200000, 250000, 'https://hh.ru/vacancy/2')
        ]
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        # Выполнение
        db_manager = DBManager(db_params)
        result = db_manager.get_vacancies_with_keyword('python')

        # Проверка
        assert len(result) == 2
        assert 'Python' in result[0][1]
        assert 'Python' in result[1][1]


# Запуск тестов
if __name__ == '__main__':
    pytest.main([__file__, '-v'])

