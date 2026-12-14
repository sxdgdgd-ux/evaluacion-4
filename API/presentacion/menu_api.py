from auxiliares import menus
from presentacion.presentacion_posts import (
    listar_posts, buscar_post, nuevo_post, modificar_post, borrar_post
)
from presentacion.presentacion_comments import (
    listar_comentarios, buscar_comentario, listar_comentarios_post,
    nuevo_comentario, modificar_comentario, borrar_comentario
)
from presentacion.presentacion_albums import (
    listar_albums, buscar_album, listar_albums_usuario,
    nuevo_album, modificar_album, borrar_album
)
from presentacion.presentacion_photos import (
    listar_fotos, buscar_foto, listar_fotos_album,
    nueva_foto, modificar_foto, borrar_foto
)
from presentacion.presentacion_todos import (
    listar_todos, buscar_todo, listar_todos_usuario,
    nuevo_todo, modificar_todo, borrar_todo
)
from presentacion.presentacion_users import (
    listar_usuarios, buscar_usuario, nuevo_usuario, modificar_usuario, borrar_usuario
)


def mostrar_menu(menu, titulo=menus.nombre_app):
    print(f'\n{titulo}')
    print('=' * len(titulo))
    for numero, opcion in menu.items():
        print(f'{numero}. {opcion}')


def cargar_menu_principal():
    mostrar_menu(menus.menu_principal)
    return input('\nSeleccione una opción: ').strip()


def cargar_sub_menu(menu, titulo):
    while True:
        mostrar_menu(menu, titulo)
        opcion = input('\nSeleccione una opción: ').strip()
        if opcion == '0':
            break
        elif opcion in [str(n) for n in menu if n != 0]:
            yield opcion
        else:
            print('Opción ingresada no corresponde...\nIngrese nuevamente')


def menu_de_posts():
    for opcion in cargar_sub_menu(menus.menu_posts, 'Posts'):
        match opcion:
            case '1':
                listar_posts()
            case '2':
                buscar_post()
            case '3':
                nuevo_post()
            case '4':
                modificar_post()
            case '5':
                borrar_post()


def menu_de_comentarios():
    for opcion in cargar_sub_menu(menus.menu_comments, 'Comments'):
        match opcion:
            case '1':
                listar_comentarios()
            case '2':
                buscar_comentario()
            case '3':
                listar_comentarios_post()
            case '4':
                nuevo_comentario()
            case '5':
                modificar_comentario()
            case '6':
                borrar_comentario()


def menu_de_albums():
    for opcion in cargar_sub_menu(menus.menu_albums, 'Albums'):
        match opcion:
            case '1':
                listar_albums()
            case '2':
                buscar_album()
            case '3':
                listar_albums_usuario()
            case '4':
                nuevo_album()
            case '5':
                modificar_album()
            case '6':
                borrar_album()


def menu_de_fotos():
    for opcion in cargar_sub_menu(menus.menu_photos, 'Photos'):
        match opcion:
            case '1':
                listar_fotos()
            case '2':
                buscar_foto()
            case '3':
                listar_fotos_album()
            case '4':
                nueva_foto()
            case '5':
                modificar_foto()
            case '6':
                borrar_foto()


def menu_de_todos():
    for opcion in cargar_sub_menu(menus.menu_todos, 'Todos'):
        match opcion:
            case '1':
                listar_todos()
            case '2':
                buscar_todo()
            case '3':
                listar_todos_usuario()
            case '4':
                nuevo_todo()
            case '5':
                modificar_todo()
            case '6':
                borrar_todo()


def menu_de_usuarios():
    for opcion in cargar_sub_menu(menus.menu_users, 'Users'):
        match opcion:
            case '1':
                listar_usuarios()
            case '2':
                buscar_usuario()
            case '3':
                nuevo_usuario()
            case '4':
                modificar_usuario()
            case '5':
                borrar_usuario()


def menu_principal_api():
    while True:
        opcion_principal = cargar_menu_principal()
        match opcion_principal:
            case '1':
                menu_de_posts()
            case '2':
                menu_de_comentarios()
            case '3':
                menu_de_albums()
            case '4':
                menu_de_fotos()
            case '5':
                menu_de_todos()
            case '6':
                menu_de_usuarios()
            case '0':
                print('Saliendo...')
                break
            case _:
                print('Opción ingresada no corresponde...\nIngrese nuevamente')