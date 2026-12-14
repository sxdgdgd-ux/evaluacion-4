import requests
from auxiliares.urls import url_photos


def obtener_fotos():
    try:
        respuesta = requests.get(url_photos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener las fotos')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def obtener_foto(id_foto):
    try:
        respuesta = requests.get(f'{url_photos}/{id_foto}', timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Foto no encontrada')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def obtener_fotos_por_album(id_album):
    try:
        respuesta = requests.get(url_photos, params={'albumId': id_album}, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener las fotos del álbum')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def crear_foto(datos):
    try:
        respuesta = requests.post(url_photos, json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al crear la foto')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def actualizar_foto(id_foto, datos):
    try:
        respuesta = requests.put(f'{url_photos}/{id_foto}', json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al actualizar la foto')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def eliminar_foto(id_foto):
    try:
        respuesta = requests.delete(f'{url_photos}/{id_foto}', timeout=10)
        return 200 <= respuesta.status_code < 300
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return False