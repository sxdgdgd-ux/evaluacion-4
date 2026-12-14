import requests
from auxiliares.urls import url_posts


def obtener_posts():
    try:
        respuesta = requests.get(url_posts, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener los posts')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def obtener_post(id_post):
    try:
        respuesta = requests.get(f'{url_posts}/{id_post}', timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Post no encontrado')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def crear_post(datos):
    try:
        respuesta = requests.post(url_posts, json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al crear el post')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def actualizar_post(id_post, datos):
    try:
        respuesta = requests.put(f'{url_posts}/{id_post}', json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al actualizar el post')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def eliminar_post(id_post):
    try:
        respuesta = requests.delete(f'{url_posts}/{id_post}', timeout=10)
        return 200 <= respuesta.status_code < 300
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return False