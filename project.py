import requests
import json

url = "https://api.hh.ru/vacancies"
params = {
    "text": "Python разработчик",
    "area": 1,
    "per_page": 10
}

all_vacancies = []
page = 0

while len(all_vacancies) < 50:  # собираем 50 вакансий
    params["page"] = page
    print(f"Загружаю страницу {page + 1}...")
    
    response = requests.get(url, params=params)
    data = response.json()
    
    if not data['items']:
        break
    
    for vacancy in data['items']:
        title = vacancy["name"].lower()
        if "python" in title:
            # Безопасно получаем зарплату
            salary_data = vacancy.get("salary")
            salary_from = None
            salary_currency = None
            
            if salary_data and isinstance(salary_data, dict):
                salary_from = salary_data.get("from")
                salary_currency = salary_data.get("currency")
            
            all_vacancies.append({
                "title": vacancy["name"],
                "company": vacancy["employer"]["name"],
                "salary_from": salary_from,
                "salary_currency": salary_currency,
                "url": vacancy["alternate_url"]
            })
    
    page += 1

print(f"\n✅ Найдено {len(all_vacancies)} Python-вакансий")

# Сохраняем в JSON
with open("vacancies.json", "w", encoding="utf-8") as f:
    json.dump(all_vacancies, f, ensure_ascii=False, indent=2)

print(f" Сохранено в файл vacancies.json")