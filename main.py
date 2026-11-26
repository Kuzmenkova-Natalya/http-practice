import requests
import os
from dotenv import load_dotenv

load_dotenv()                      
api_url = os.getenv("API_URL")     

            
try:   
    application = {'title': 'Заявка',
                   'body': 'Хочу купить 20 кресел',
                   'userId': 1}
    timeout=10
    
    r_get = requests.get(f'{api_url}/users', timeout=timeout)
    r_get.raise_for_status()
    r_get_data = r_get.json()
    
    for user in r_get_data:
        print(user['name'], user['email'])
    
    r_post = requests.post(f'{api_url}/posts', json=application, timeout=timeout)
    
    if r_post.status_code not in(200, 201):
        print('Не удалось отправить запрос, код ошибки:', r_post.status_code)
    else:
        print('Ответ сервера:',r_post.json(), 'Код сервера:', r_post.status_code)

except requests.exceptions.HTTPError as e:
    print("Сервер вернул ошибку:", e)
    
except requests.exceptions.RequestException as e:
    print('Не удалось подключиться', e)
    
вывод - 
Не удалось подключиться HTTPSConnectionPool(host='jsonplaceholder.typicode.com', port=443): Max retries exceeded with url: /users (Caused by NameResolutionError("HTTPSConnection(host='jsonplaceholder.typicode.com', port=443): Failed to resolve 'jsonplaceholder.typicode.com' ([Errno 11001] getaddrinfo failed)"))