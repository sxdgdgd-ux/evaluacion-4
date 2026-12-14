from prettytable import PrettyTable
from auxiliares.validaciones import pedir_texto, pedir_id_album, pedir_id_foto
from negocio.negocio_photos import (
    obtener_fotos, obtener_foto, obtener_fotos_por_album,
    crear_foto, actualizar_foto, eliminar_foto
)


def imprimir_foto(foto):
    tabla = PrettyTable()
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_row(['albumId', foto.get('albumId', '')])
    tabla.add_row(['id', foto.get('id', '')])
    tabla.add_row(['title', foto.get('title', '')])
    tabla.add_row(['url', foto.get('url', '')])
    tabla.add_row(['thumbnailUrl', foto.get('thumbnailUrl', '')])
    print(tabla)


def pedir_datos_foto():
    return {
        'albumId': int(pedir_id_album()),
        'title': pedir_texto('Título'),
        'url': pedir_texto('URL'),
        'thumbnailUrl': pedir_texto('URL miniatura'),
    }


def listar_fotos():
    for foto in obtener_fotos():
        imprimir_foto(foto)


def buscar_foto():
    foto = obtener_foto(pedir_id_foto())
    if foto:
        imprimir_foto(foto)


def listar_fotos_album():
    fotos = obtener_fotos_por_album(pedir_id_album())
    if not fotos:
        print('El álbum no tiene fotos')
    for foto in fotos:
        imprimir_foto(foto)


def nueva_foto():
    foto = crear_foto(pedir_datos_foto())
    if foto:
        print('\nFoto creada:')
        imprimir_foto(foto)


def modificar_foto():
    id_foto = pedir_id_foto()
    datos = pedir_datos_foto()
    datos['id'] = int(id_foto)
    foto = actualizar_foto(id_foto, datos)
    if foto:
        print('\nFoto actualizada:')
        imprimir_foto(foto)


def borrar_foto():
    if eliminar_foto(pedir_id_foto()):
        print('Foto eliminada correctamente')
    else:
        print('No se pudo eliminar la foto')