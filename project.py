import requests
import sqlite3
class Vacancy:
    def __init__(self, title, company, salary_from, salary_currency, url):
        self.title = title
        self.company = company
        self.salary_from = salary_from
        self.salary_currency = salary_currency
        self.url = url

    def display(self):
        print(f"{self.title}")
        print(f"Компания: {self.company}")
        if self.salary_from:
            print(f"Зарплата: от {self.salary_from} {self.salary_currency}")
        else:
            print("Зарплата: не указана")
        print(f"Ссылка: {self.url}")
        print("-" * 50)

def init_db():
    conn = sqlite3.connect("vacancies.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS vacancies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            company TEXT,
            salary_from INTEGER,
            salary_currency TEXT,
            url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
    print("База данных готова")

def save_vacancy_to_db(vacancy):
    conn = sqlite3.connect("vacancies.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO vacancies (title, company, salary_from, salary_currency, url)
        VALUES (?, ?, ?, ?, ?)
    """, (vacancy.title, vacancy.company, vacancy.salary_from, vacancy.salary_currency, vacancy.url))
    conn.commit()
    conn.close()

def save_vacancies_to_db(vacancies):
    for v in vacancies:
        save_vacancy_to_db(v)
    print(f"Сохранено {len(vacancies)} вакансий в БД")
def parse_hh(limit=30):
    """Парсит вакансии с hh.ru, возвращает список объектов Vacancy"""
    url = "https://api.hh.ru/vacancies"
    params = {
        "text": "Python разработчик",
        "area": 1,         
        "per_page": 10
    }

    all_vacancies = []
    page = 0

    while len(all_vacancies) < limit:
        params["page"] = page
        response = requests.get(url, params=params)
        data = response.json()

        if not data["items"]:
            break

        for item in data["items"]:
            title = item["name"].lower()
            if "python" in title:
                salary = item.get("salary")
                salary_from = None
                salary_currency = None
                if salary:
                    salary_from = salary.get("from")
                    salary_currency = salary.get("currency")

                vac = Vacancy(
                    title=item["name"],
                    company=item["employer"]["name"],
                    salary_from=salary_from,
                    salary_currency=salary_currency,
                    url=item["alternate_url"]
                )
                all_vacancies.append(vac)
                vac.display()

        page += 1

    print(f" hh.ru: найдено {len(all_vacancies)} Python-вакансий")
    return all_vacancies

def main():
    print("Запуск парсера вакансий (hh.ru → SQLite)\n")
    init_db()
    vacancies = parse_hh(limit=30)
    save_vacancies_to_db(vacancies)
    print(f"\n ИТОГО: {len(vacancies)} вакансий сохранено в vacancies.db")

if __name__ == "__main__":
    main()