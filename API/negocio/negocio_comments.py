
import requests
from auxiliares.urls import url_comments


def obtener_comentarios():
    try:
        respuesta = requests.get(url_comments, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener los comentarios')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def obtener_comentario(id_comentario):
    try:
        respuesta = requests.get(f'{url_comments}/{id_comentario}', timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Comentario no encontrado')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def obtener_comentarios_por_post(id_post):
    try:
        respuesta = requests.get(url_comments, params={'postId': id_post}, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener los comentarios del post')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def crear_comentario(datos):
    try:
        respuesta = requests.post(url_comments, json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al crear el comentario')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def actualizar_comentario(id_comentario, datos):
    try:
        respuesta = requests.put(f'{url_comments}/{id_comentario}', json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al actualizar el comentario')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def eliminar_comentario(id_comentario):
    try:
        respuesta = requests.delete(f'{url_comments}/{id_comentario}', timeout=10)
        return 200 <= respuesta.status_code < 300
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return False
