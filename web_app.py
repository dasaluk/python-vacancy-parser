from flask import Flask, render_template_string
import requests
import json

app = Flask(__name__)

# HTML шаблон для страницы
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Python вакансии</title>
    <meta charset="utf-8">
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        h1 {
            color: #306998;
            text-align: center;
            margin-bottom: 10px;
        }
        .subtitle {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
        }
        .vacancy {
            background: white;
            border-radius: 10px;
            padding: 20px;
            margin: 15px 0;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            transition: transform 0.2s;
        }
        .vacancy:hover {
            transform: translateX(5px);
            box-shadow: 0 4px 10px rgba(0,0,0,0.15);
        }
        .title {
            font-size: 20px;
            font-weight: bold;
            color: #0066cc;
            margin-bottom: 8px;
        }
        .company {
            color: #666;
            margin: 8px 0;
            font-size: 16px;
        }
        .salary {
            color: #00aa00;
            font-weight: bold;
            margin: 8px 0;
            font-size: 18px;
        }
        .url {
            margin-top: 10px;
        }
        .url a {
            color: #306998;
            text-decoration: none;
            background: #f0f0f0;
            padding: 5px 10px;
            border-radius: 5px;
            font-size: 14px;
        }
        .url a:hover {
            background: #306998;
            color: white;
        }
        .count {
            text-align: center;
            background: #306998;
            color: white;
            padding: 10px;
            border-radius: 8px;
            margin-bottom: 20px;
            font-size: 18px;
        }
        .footer {
            text-align: center;
            margin-top: 30px;
            color: #999;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <h1>🐍 Python-разработчик</h1>
    <div class="subtitle">Актуальные вакансии с hh.ru</div>
    <div class="count">📊 Найдено вакансий: {{ vacancies|length }}</div>
    
    {% for v in vacancies %}
    <div class="vacancy">
        <div class="title">{{ v.title }}</div>
        <div class="company">🏢 {{ v.company }}</div>
        <div class="salary">
            💰 {% if v.salary_from %}
                от {{ v.salary_from }} {{ v.salary_currency }}
            {% else %}
                Зарплата не указана
            {% endif %}
        </div>
        <div class="url">
            <a href="{{ v.url }}" target="_blank">📎 Подробнее на hh.ru →</a>
        </div>
    </div>
    {% endfor %}
    
    <div class="footer">
        Данные получены с hh.ru через официальное API
    </div>
</body>
</html>
"""

def get_vacancies():
    """Получает вакансии с hh.ru"""
    url = "https://api.hh.ru/vacancies"
    params = {
        "text": "Python разработчик",
        "area": 1,  # Москва
        "per_page": 10
    }
    
    all_vacancies = []
    page = 0
    
    while len(all_vacancies) < 50:
        params["page"] = page
        response = requests.get(url, params=params)
        data = response.json()
        
        if not data['items']:
            break
        
        for vacancy in data['items']:
            title = vacancy["name"].lower()
            if "python" in title:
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
    
    return all_vacancies

@app.route('/')
def index():
    """Главная страница с вакансиями"""
    vacancies = get_vacancies()
    return render_template_string(HTML_TEMPLATE, vacancies=vacancies)

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 ЗАПУСК ВЕБ-СЕРВЕРА")
    print("=" * 50)
    print("🌐 Открой в браузере: http://localhost:5000")
    print("🛑 Чтобы остановить сервер, нажми Ctrl+C")
    print("=" * 50)
    app.run(debug=True, port=5001)