import os
import sqlite3
from flask import Flask, render_template_string

app = Flask(__name__)


class VacancyDB:
    def _connect(self):
        return sqlite3.connect('vacancies.db')
    
    def get_all(self):
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row 
            cur = conn.cursor()
            cur.execute('SELECT title, company, salary_from, salary_currency, url FROM vacancies')
            return cur.fetchall()  

def load_env():
    if not os.path.exists('.env'):
        return
    with open('.env', 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                key, value = line.split('=', 1)
                os.environ[key] = value

load_env()

db = VacancyDB()

app = Flask(__name__)

@app.route('/')
def index():
    vacancies = db.get_all()
    
    html = '''
    <h1> Вакансии Python</h1>
    <p>Всего: {{ vacancies|length }}</p>
    {% for v in vacancies %}
        <div style="border:1px solid #ddd; margin:10px 0; padding:10px">
            <b>{{ v['title'] }}</b><br>
             {{ v['company'] }}<br>
             {% if v['salary_from'] %}от {{ v['salary_from'] }} {{ v['salary_currency'] }}{% else %}не указана{% endif %}<br>
            <a href="{{ v['url'] }}" target="_blank"> Смотреть вакансию</a>
        </div>
    {% endfor %}
    '''
    return render_template_string(html, vacancies=vacancies)

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    print(f"Сервер запущен на http://localhost:{port}")
    app.run(debug=True, port=port)