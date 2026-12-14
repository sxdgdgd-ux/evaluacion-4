from prettytable import PrettyTable
from auxiliares.validaciones import pedir_texto, pedir_user_id, pedir_id_post
from negocio.negocio_posts import (
    obtener_posts, obtener_post, crear_post, actualizar_post, eliminar_post
)


def imprimir_post(post):
    tabla = PrettyTable()
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_row(['userId', post.get('userId', '')])
    tabla.add_row(['id', post.get('id', '')])
    tabla.add_row(['title', post.get('title', '')])
    tabla.add_row(['body', post.get('body', '')])
    print(tabla)


def pedir_datos_post():
    return {
        'userId': int(pedir_user_id()),
        'title': pedir_texto('Título'),
        'body': pedir_texto('Contenido'),
    }


def listar_posts():
    for post in obtener_posts():
        imprimir_post(post)


def buscar_post():
    post = obtener_post(pedir_id_post())
    if post:
        imprimir_post(post)


def nuevo_post():
    post = crear_post(pedir_datos_post())
    if post:
        print('\nPost creado:')
        imprimir_post(post)


def modificar_post():
    id_post = pedir_id_post()
    datos = pedir_datos_post()
    datos['id'] = int(id_post)
    post = actualizar_post(id_post, datos)
    if post:
        print('\nPost actualizado:')
        imprimir_post(post)


def borrar_post():
    if eliminar_post(pedir_id_post()):
        print('Post eliminado correctamente')
    else:
        print('No se pudo eliminar el post')