from flask import Flask, render_template, request
import pandas as pd
import random

app = Flask(__name__)

# 1. загрузка данных
try:
    df = pd.read_csv('Quote_data.csv')
except FileNotFoundError:
    df = pd.DataFrame(columns=['Quote', 'Author', 'Tags'])

# 2. главная логика 
@app.route('/', methods=['GET', 'POST'])
def index():
    quotes_to_show = get_random_quotes(50)
    search_topic = ""

    if request.method == 'POST':
        search_topic = request.form.get('topic', '').strip().lower()
        
        if search_topic:
            filtered_quotes = df[df['Tags'].str.lower().str.contains(search_topic, na=False)]
            
            if not filtered_quotes.empty:
                quotes_to_show = filtered_quotes[['Quote', 'Author']].to_dict('records')
            else:
                quotes_to_show = [{'Quote': f'К сожалению, цитат с тегом "{search_topic}" не нашлось.', 'Author': ''}]

    return render_template('index.html', quotes=quotes_to_show, search_topic=search_topic)

# 3. случайные цитаты
def get_random_quotes(n=50):
    """
    Возвращает n случайных цитат из датасета.
    """
    if df.empty or len(df) == 0:
        return [{'Quote': 'База данных с цитатами не загружена.', 'Author': ''}]
    
    try:
        # Берем минимум из n и общего количества строк, чтобы избежать ошибки,
        # если цитат в файле меньше 50
        random_quotes = df.sample(min(n, len(df)), random_state=1)
        return random_quotes[['Quote', 'Author']].to_dict('records')
    except ValueError:
        return df[['Quote', 'Author']].to_dict('records')

if __name__ == '__main__':
    app.run(debug=True)