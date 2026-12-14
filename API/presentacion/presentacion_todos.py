from prettytable import PrettyTable
from auxiliares.validaciones import (
    pedir_texto, pedir_user_id, pedir_id_todo, pedir_completada
)
from negocio.negocio_todos import (
    obtener_todos, obtener_todo, obtener_todos_por_usuario,
    crear_todo, actualizar_todo, eliminar_todo
)


def imprimir_todo(todo):
    tabla = PrettyTable()
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_row(['userId', todo.get('userId', '')])
    tabla.add_row(['id', todo.get('id', '')])
    tabla.add_row(['title', todo.get('title', '')])
    tabla.add_row(['completed', 'Sí' if todo.get('completed') else 'No'])
    print(tabla)


def pedir_datos_todo():
    return {
        'userId': int(pedir_user_id()),
        'title': pedir_texto('Título'),
        'completed': pedir_completada(),
    }


def listar_todos():
    for todo in obtener_todos():
        imprimir_todo(todo)


def buscar_todo():
    todo = obtener_todo(pedir_id_todo())
    if todo:
        imprimir_todo(todo)


def listar_todos_usuario():
    todos = obtener_todos_por_usuario(pedir_user_id())
    if not todos:
        print('El usuario no tiene tareas')
    for todo in todos:
        imprimir_todo(todo)


def nuevo_todo():
    todo = crear_todo(pedir_datos_todo())
    if todo:
        print('\nTarea creada:')
        imprimir_todo(todo)


def modificar_todo():
    id_todo = pedir_id_todo()
    datos = pedir_datos_todo()
    datos['id'] = int(id_todo)
    todo = actualizar_todo(id_todo, datos)
    if todo:
        print('\nTarea actualizada:')
        imprimir_todo(todo)


def borrar_todo():
    if eliminar_todo(pedir_id_todo()):
        print('Tarea eliminada correctamente')
    else:
        print('No se pudo eliminar la tarea')