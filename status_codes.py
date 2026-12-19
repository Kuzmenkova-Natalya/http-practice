import requests

def check(url):

    try:
        timeout = 3
        r = requests.get(url, timeout=timeout)
        
        if r.status_code == 200:
            print('Успешно')
        elif r.status_code == 401:
            print('Нет доступа')
        elif r.status_code == 404:
            print('Не найдено')
        elif  500 <= r.status_code < 600:
            print('Ошибка на стороне сервера')
        else:
            print('Другой код:', r.status_code)
    except requests.exceptions.Timeout:
        print('Сервер не отвечает')
    except requests.exceptions.ConnectionError:
        print('Нет соединения')

check('https://httpbin.org/status/200')
check('https://httpbin.org/status/401')
check('https://httpbin.org/status/404')
check('https://httpbin.org/status/503')
check('https://httpbin.org/delay/5')
    
