# HTTP Practice

Практика работы с HTTP-запросами в Python: `requests`, обработка статусов, таймаутов, ошибок соединения, Basic Auth и Bearer-авторизация.

## Файлы

- `main.py` — GET и POST запросы с обработкой ошибок.
- `basic_auth.py` — Basic Auth через `httpbin.org/basic-auth` (верный пароль, неверный пароль, без авторизации).
- `status_codes.py` — Проверка статусов 200/401/404/503 и таймаута (`timeout=3`, `delay/5`).
- `bearer.py` — Bearer-авторизация: запрос с токеном и без токена.

## Запуск

1. Установите зависимости:
   pip install requests python-dotenv

2. Создайте .env в корне проекта:
  LOGIN=ваш_логин
  PASSWORD=ваш_пароль
  API_TOKEN=ваш_токен

3. Запустите нужный файл:
  python main.py
  python basic_auth.py.py
  python status_codes.py
  python bearer.py
