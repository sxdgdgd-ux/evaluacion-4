from prettytable import PrettyTable
from auxiliares.validaciones import (
    pedir_texto, pedir_email, pedir_id_post, pedir_id_comentario
)
from negocio.negocio_comments import (
    obtener_comentarios, obtener_comentario, obtener_comentarios_por_post,
    crear_comentario, actualizar_comentario, eliminar_comentario
)


def imprimir_comentario(comentario):
    tabla = PrettyTable()
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_row(['postId', comentario.get('postId', '')])
    tabla.add_row(['id', comentario.get('id', '')])
    tabla.add_row(['name', comentario.get('name', '')])
    tabla.add_row(['email', comentario.get('email', '')])
    tabla.add_row(['body', comentario.get('body', '')])
    print(tabla)


def pedir_datos_comentario():
    return {
        'postId': int(pedir_id_post()),
        'name': pedir_texto('Nombre'),
        'email': pedir_email(),
        'body': pedir_texto('Comentario'),
    }


def listar_comentarios():
    for comentario in obtener_comentarios():
        imprimir_comentario(comentario)


def buscar_comentario():
    comentario = obtener_comentario(pedir_id_comentario())
    if comentario:
        imprimir_comentario(comentario)


def listar_comentarios_post():
    comentarios = obtener_comentarios_por_post(pedir_id_post())
    if not comentarios:
        print('El post no tiene comentarios')
    for comentario in comentarios:
        imprimir_comentario(comentario)


def nuevo_comentario():
    comentario = crear_comentario(pedir_datos_comentario())
    if comentario:
        print('\nComentario creado:')
        imprimir_comentario(comentario)


def modificar_comentario():
    id_comentario = pedir_id_comentario()
    datos = pedir_datos_comentario()
    datos['id'] = int(id_comentario)
    comentario = actualizar_comentario(id_comentario, datos)
    if comentario:
        print('\nComentario actualizado:')
        imprimir_comentario(comentario)


def borrar_comentario():
    if eliminar_comentario(pedir_id_comentario()):
        print('Comentario eliminado correctamente')
    else:
        print('No se pudo eliminar el comentario')