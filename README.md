# DeCoded. Установка

## 1. Создать виртуальное окружение 
### Windows
`python -m venv venv`

`venv\Scripts\activate`

### Linux / Mac
`python3 -m venv venv`

`source venv/bin/activate`

## 2. Установить зависимости
`pip install -r requirements.txt`

## 3. Создание .env
Создать файл .env, структуру взять из файла .env.example. Указать secret_key, api_key 

## 4. Запустить сервер
`python app.py`
http://127.0.0.1:5000

## Структура проекта
```
flask_app/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── .env.example
│
├── templates/
│   └── index.html
│
└── static/
```
