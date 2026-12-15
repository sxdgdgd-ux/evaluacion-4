from prettytable import PrettyTable
from auxiliares.validaciones import pedir_texto, pedir_email, pedir_user_id
from negocio.negocio_users import (
    obtener_usuarios, obtener_usuario, crear_usuario, actualizar_usuario, eliminar_usuario
)


def imprimir_usuario(usuario):
    direccion = usuario.get('address', {})
    geo = direccion.get('geo', {})
    empresa = usuario.get('company', {})
    tabla = PrettyTable()
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_row(['id', usuario.get('id', '')])
    tabla.add_row(['name', usuario.get('name', '')])
    tabla.add_row(['username', usuario.get('username', '')])
    tabla.add_row(['email', usuario.get('email', '')])
    tabla.add_row(['phone', usuario.get('phone', '')])
    tabla.add_row(['website', usuario.get('website', '')])
    tabla.add_row(['street', direccion.get('street', '')])
    tabla.add_row(['suite', direccion.get('suite', '')])
    tabla.add_row(['city', direccion.get('city', '')])
    tabla.add_row(['zipcode', direccion.get('zipcode', '')])
    tabla.add_row(['geo.lat', geo.get('lat', '')])
    tabla.add_row(['geo.lng', geo.get('lng', '')])
    tabla.add_row(['company', empresa.get('name', '')])
    tabla.add_row(['company.catchPhrase', empresa.get('catchPhrase', '')])
    tabla.add_row(['company.bs', empresa.get('bs', '')])
    print(tabla)


def pedir_datos_usuario():
    return {
        'name': pedir_texto('Nombre'),
        'username': pedir_texto('Username'),
        'email': pedir_email(),
        'phone': pedir_texto('Teléfono'),
        'website': pedir_texto('Sitio web'),
        'address': {
            'street': pedir_texto('Calle'),
            'suite': pedir_texto('Suite'),
            'city': pedir_texto('Ciudad'),
            'zipcode': pedir_texto('Código postal'),
            'geo': {
                'lat': pedir_texto('Latitud'),
                'lng': pedir_texto('Longitud'),
            },
        },
        'company': {
            'name': pedir_texto('Empresa'),
            'catchPhrase': pedir_texto('Frase de la empresa'),
            'bs': pedir_texto('Actividad de la empresa'),
        },
    }


def listar_usuarios():
    for usuario in obtener_usuarios():
        imprimir_usuario(usuario)


def buscar_usuario():
    usuario = obtener_usuario(pedir_user_id())
    if usuario:
        imprimir_usuario(usuario)


def nuevo_usuario():
    usuario = crear_usuario(pedir_datos_usuario())
    if usuario:
        print('\nUsuario creado:')
        imprimir_usuario(usuario)


def modificar_usuario():
    id_usuario = pedir_user_id()
    datos = pedir_datos_usuario()
    datos['id'] = int(id_usuario)
    usuario = actualizar_usuario(id_usuario, datos)
    if usuario:
        print('\nUsuario actualizado:')
        imprimir_usuario(usuario)


def borrar_usuario():
    if eliminar_usuario(pedir_user_id()):
        print('Usuario eliminado correctamente')
    else:
        print('No se pudo eliminar el usuario')