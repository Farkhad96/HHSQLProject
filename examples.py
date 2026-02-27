"""Примеры использования DBManager."""
from config import Config
from src.database.db_manager import DBManager


def print_separator(title: str = ""):
    """Выводит разделитель с заголовком."""
    print("\n" + "=" * 80)
    if title:
        print(f" {title}")
        print("=" * 80)


def example_usage():
    """Примеры использования методов DBManager."""

    # Создаем экземпляр DBManager
    db_manager = DBManager(Config.get_db_params())

    # 1. Получить список компаний и количество вакансий
    print_separator("1. Список компаний и количество вакансий")
    companies = db_manager.get_companies_and_vacancies_count()

    print(f"{'Компания':<40} {'Количество вакансий':>20}")
    print("-" * 80)
    for company_name, vacancy_count in companies:
        print(f"{company_name:<40} {vacancy_count:>20}")

    # 2. Получить среднюю зарплату
    print_separator("2. Средняя зарплата по вакансиям")
    avg_salary = db_manager.get_avg_salary()
    print(f"Средняя зарплата: {avg_salary:,.2f} руб.")

    # 3. Получить все вакансии
    print_separator("3. Все вакансии (первые 5)")
    all_vacancies = db_manager.get_all_vacancies()

    for i, (company, vacancy, salary_from, salary_to, url) in enumerate(all_vacancies[:5], 1):
        print(f"\n{i}. {company}")
        print(f"   Вакансия: {vacancy}")

        if salary_from and salary_to:
            print(f"   Зарплата: {salary_from:,} - {salary_to:,} руб.")
        elif salary_from:
            print(f"   Зарплата: от {salary_from:,} руб.")
        elif salary_to:
            print(f"   Зарплата: до {salary_to:,} руб.")
        else:
            print(f"   Зарплата: Не указана")

        print(f"   Ссылка: {url}")

    print(f"\nВсего вакансий: {len(all_vacancies)}")

    # 4. Получить вакансии с зарплатой выше средней
    print_separator("4. Вакансии с зарплатой выше средней (первые 5)")
    high_salary_vacancies = db_manager.get_vacancies_with_higher_salary()

    for i, (company, vacancy, salary_from, salary_to, url) in enumerate(high_salary_vacancies[:5], 1):
        print(f"\n{i}. {company}")
        print(f"   Вакансия: {vacancy}")

        if salary_from and salary_to:
            print(f"   Зарплата: {salary_from:,} - {salary_to:,} руб.")
        elif salary_from:
            print(f"   Зарплата: от {salary_from:,} руб.")
        elif salary_to:
            print(f"   Зарплата: до {salary_to:,} руб.")

        print(f"   Ссылка: {url}")

    print(f"\nВсего вакансий с высокой зарплатой: {len(high_salary_vacancies)}")

    # 5. Поиск вакансий по ключевому слову
    keywords = ['python', 'java', 'developer', 'аналитик']

    for keyword in keywords:
        print_separator(f"5. Поиск вакансий по ключевому слову: '{keyword}'")
        vacancies = db_manager.get_vacancies_with_keyword(keyword)

        if vacancies:
            # Показываем первые 3 вакансии
            for i, (company, vacancy, salary_from, salary_to, url) in enumerate(vacancies[:3], 1):
                print(f"\n{i}. {company}")
                print(f"   Вакансия: {vacancy}")

                if salary_from and salary_to:
                    print(f"   Зарплата: {salary_from:,} - {salary_to:,} руб.")
                elif salary_from:
                    print(f"   Зарплата: от {salary_from:,} руб.")
                elif salary_to:
                    print(f"   Зарплата: до {salary_to:,} руб.")
                else:
                    print(f"   Зарплата: Не указана")

            print(f"\nВсего найдено: {len(vacancies)} вакансий")
        else:
            print(f"Вакансии с ключевым словом '{keyword}' не найдены")

    print_separator("Примеры завершены")


if __name__ == '__main__':
    try:
        example_usage()
    except Exception as e:
        print(f"Ошибка при выполнении примеров: {e}")
        print("\nУбедитесь, что:")
        print("1. PostgreSQL установлен и запущен")
        print("2. Создан файл .env с параметрами подключения к БД")
        print("3. Запущен main.py для заполнения базы данных")

