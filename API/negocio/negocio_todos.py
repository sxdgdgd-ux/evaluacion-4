import requests
from auxiliares.urls import url_todos


def obtener_todos():
    try:
        respuesta = requests.get(url_todos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener las tareas')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def obtener_todo(id_todo):
    try:
        respuesta = requests.get(f'{url_todos}/{id_todo}', timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Tarea no encontrada')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def obtener_todos_por_usuario(id_usuario):
    try:
        respuesta = requests.get(url_todos, params={'userId': id_usuario}, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al obtener las tareas del usuario')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return []


def crear_todo(datos):
    try:
        respuesta = requests.post(url_todos, json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al crear la tarea')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def actualizar_todo(id_todo, datos):
    try:
        respuesta = requests.put(f'{url_todos}/{id_todo}', json=datos, timeout=10)
        if 200 <= respuesta.status_code < 300:
            return respuesta.json()
        print('Error al actualizar la tarea')
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return None


def eliminar_todo(id_todo):
    try:
        respuesta = requests.delete(f'{url_todos}/{id_todo}', timeout=10)
        return 200 <= respuesta.status_code < 300
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación: {e}')
    return False