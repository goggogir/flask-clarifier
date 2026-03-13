from flask import Flask, render_template, request, jsonify, session
import os
import requests
import markdown
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
# app.secret_key = 'your_secret_key_here'  # Для сессий

# DeepSeek через ChatAnywhere
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY") 
DEEPSEEK_URL = os.getenv("DEEPSEEK_URL")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL")

@app.route('/', methods=['GET', 'POST'])
def index():
    if 'messages' not in session:
        session['messages'] = [{"role": "system", "content": "You are a helpful assistant."}]

    explanation = None
    if request.method == 'POST':
        app.logger.info(f"POST to {DEEPSEEK_URL} using model {DEEPSEEK_MODEL}")
        topic = request.form.get('topic', '').strip()
        mode = request.form.get('mode', '')
        if topic:
            # prompt в зависимости от стиля
            style_prompts = {
                "👵 Как бабушка": "Объясни тему максимально просто, как бабушка рассказывает внуку, используя простые аналогии из повседневной жизни.",
                "😂 Как мем": "Объясни тему в юмористическом стиле, как в мемах, с сарказмом и смешными аналогиями.",
                "🎮 Как RPG": "Объясни тему через аналогии из ролевой игры (RPG), используя термины из игр, квесты, уровни и т.д.",
                "🍔 Через еду": "Объясни тему через аналогии с приготовлением еды, ингредиентами и процессами кухни.",
                "🧒 Как ребёнку": "Объясни тему максимально упрощённо, как маленькому ребёнку, используя короткие предложения и простые слова.",
                "📚 Как профессор": "Объясни тему научно и подробно, как профессор в университете, с терминами и объяснениями."
            }
            style_instruction = style_prompts.get(mode, "Объясни тему.")
            prompt = f"{style_instruction} Тема: {topic}"

            session['messages'].append({"role": "user", "content": prompt})

            headers = {
                'Authorization': f'Bearer {DEEPSEEK_API_KEY}',
                'Content-Type': 'application/json',
            }
            payload = {
                "model": DEEPSEEK_MODEL,
                "messages": session['messages'],
                "stream": False
            }
            resp = requests.post(DEEPSEEK_URL, json=payload, headers=headers)
            if resp.ok:
                data = resp.json()
                try:
                    explanation = data['choices'][0]['message']['content']
                    # Markdown в HTML
                    explanation = markdown.markdown(explanation)
                    session['messages'].append({"role": "assistant", "content": explanation})
                except Exception:
                    explanation = "Не удалось получить ответ от модели. Попробуйте позже."
            else:
                try:
                    details = resp.json()
                except Exception:
                    details = resp.text
                explanation = f"Ошибка API {resp.status_code}: {details}"
                app.logger.error(f"DeepSeek error {resp.status_code}: {details}")

    return render_template('index.html', explanation=explanation, messages=session['messages'])

if __name__ == '__main__':
    app.run(debug=True)
