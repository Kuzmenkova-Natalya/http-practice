import requests
from requests.auth import HTTPBasicAuth
import os
from dotenv import load_dotenv

load_dotenv()
login = os.getenv('LOGIN')
password = os.getenv('PASSWORD')
url = f'https://httpbin.org/basic-auth/{login}/{password}'
timeout = 10

try:
    r = requests.get(url, auth=(login, password), timeout=timeout)
    if r.status_code == 200:
        print('Вход выполнен:', r.json())
    else:
        print('Неожиданный код:', r.status_code)
        
except requests.exceptions.Timeout as e:
        print('Истекло время подключения', e)

except requests.exceptions.RequestException as e:
        print('Сетевая ошибка', e)
        
try:
    r_2 = requests.get(url, auth=(login, 'password1'), timeout=timeout)
    if r_2.status_code == 200:
        print('Вход выполнен:', r_2.json())
        
    elif r_2.status_code == 401:
            print('Неверный логин или пароль (401)')
    else:
            print('Неожиданный код:', r_2.status_code)
        
except requests.exceptions.Timeout as e:
        print('Истекло время подключения', e)

except requests.exceptions.RequestException as e:
        print('Сетевая ошибка', e)

try:
    r_3 = requests.get(url, timeout=timeout)
    if r_3.status_code == 200:
        print('Вход выполнен:', r_3.json())
    elif r_3.status_code == 401:
        print('Неверный логин или пароль (401)')
    else:
            print('Неожиданный код:', r_3.status_code)
        
except requests.exceptions.Timeout as e:
        print('Истекло время подключения', e)

except requests.exceptions.RequestException as e:
        print('Сетевая ошибка', e)

    
