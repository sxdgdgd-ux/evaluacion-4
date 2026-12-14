from prettytable import PrettyTable
from auxiliares.validaciones import pedir_texto, pedir_user_id, pedir_id_album
from negocio.negocio_albums import (
    obtener_albums, obtener_album, obtener_albums_por_usuario,
    crear_album, actualizar_album, eliminar_album
)


def imprimir_album(album):
    tabla = PrettyTable()
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_row(['userId', album.get('userId', '')])
    tabla.add_row(['id', album.get('id', '')])
    tabla.add_row(['title', album.get('title', '')])
    print(tabla)


def pedir_datos_album():
    return {
        'userId': int(pedir_user_id()),
        'title': pedir_texto('Título'),
    }


def listar_albums():
    for album in obtener_albums():
        imprimir_album(album)


def buscar_album():
    album = obtener_album(pedir_id_album())
    if album:
        imprimir_album(album)


def listar_albums_usuario():
    albums = obtener_albums_por_usuario(pedir_user_id())
    if not albums:
        print('El usuario no tiene álbumes')
    for album in albums:
        imprimir_album(album)


def nuevo_album():
    album = crear_album(pedir_datos_album())
    if album:
        print('\nÁlbum creado:')
        imprimir_album(album)


def modificar_album():
    id_album = pedir_id_album()
    datos = pedir_datos_album()
    datos['id'] = int(id_album)
    album = actualizar_album(id_album, datos)
    if album:
        print('\nÁlbum actualizado:')
        imprimir_album(album)


def borrar_album():
    if eliminar_album(pedir_id_album()):
        print('Álbum eliminado correctamente')
    else:
        print('No se pudo eliminar el álbum')