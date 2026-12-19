import requests
import os
from dotenv import load_dotenv

load_dotenv()                      
token = os.getenv("API_TOKEN")  
   
url = 'https://httpbin.org/bearer'
headers = {'Authorization': f'Bearer {token}'}
timeout = 10

try:
    
    r_with_t = requests.get(url, headers=headers, timeout=timeout)
    r_with_t.raise_for_status()
    print('Авторизация прошла', r_with_t.json())
    
except requests.exceptions.HTTPError as e:
    code = e.response.status_code
    if code == 401:
        print('Что-то не так с токеном (401)')
    else:
        print(f'Ошибка сервера: {code}')
    
except requests.exceptions.ConnectionError:
    print('Проблема с интернет-подключением')
    
try:
    r_no_t = requests.get(url, timeout=timeout)
    r_no_t.raise_for_status()
    print('Прошло (без токена — аномалия)')
    
except requests.exceptions.HTTPError as e:
    code = e.response.status_code
    if code == 401:
        print('Что-то не так с токеном (401)')
    else:
        print(f'Ошибка сервера: {code}')
    
except requests.exceptions.ConnectionError:
    print('Проблема с интернет-подключением')
