import requests
from auxiliares.urls import url_albums


def obtener_albums():
    try:
        respuesta = requests.get(url_albums, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener los álbumes')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def obtener_album(id_album):
    try:
        respuesta = requests.get(f'{url_albums}/{id_album}', timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Álbum no encontrado')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def obtener_albums_por_usuario(id_usuario):
    try:
        respuesta = requests.get(url_albums, params={'userId': id_usuario}, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener los álbumes del usuario')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def crear_album(datos):
    try:
        respuesta = requests.post(url_albums, json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al crear el álbum')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def actualizar_album(id_album, datos):
    try:
        respuesta = requests.put(f'{url_albums}/{id_album}', json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al actualizar el álbum')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def eliminar_album(id_album):
    try:
        respuesta = requests.delete(f'{url_albums}/{id_album}', timeout=10)
        return 200 <= respuesta.status_code < 300
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return False