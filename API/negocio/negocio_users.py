import requests
from auxiliares.urls import url_users


def obtener_usuarios():
    try:
        respuesta = requests.get(url_users, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener los usuarios')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def obtener_usuario(id_usuario):
    try:
        respuesta = requests.get(f'{url_users}/{id_usuario}', timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Usuario no encontrado')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def crear_usuario(datos):
    try:
        respuesta = requests.post(url_users, json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al crear el usuario')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def actualizar_usuario(id_usuario, datos):
    try:
        respuesta = requests.put(f'{url_users}/{id_usuario}', json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al actualizar el usuario')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def eliminar_usuario(id_usuario):
    try:
        respuesta = requests.delete(f'{url_users}/{id_usuario}', timeout=10)
        return 200 <= respuesta.status_code < 300
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return False