def pedir_texto(etiqueta):
    while True:
        texto = input(f'{etiqueta}: ').strip()
        if texto:
            return texto
        print(f'{etiqueta} no puede estar vacío...\n')


def pedir_id(etiqueta, minimo, maximo):
    while True:
        valor = input(f'{etiqueta}: ').strip()
        if valor.isdigit() and minimo <= int(valor) <= maximo:
            return valor
        print(f'{etiqueta} debe estar entre {minimo} y {maximo}...\n')


def pedir_user_id():
    return pedir_id('Id Usuario', 1, 10)


def pedir_id_post():
    return pedir_id('Id Post', 1, 100)


def pedir_id_comentario():
    return pedir_id('Id Comentario', 1, 500)


def pedir_id_album():
    return pedir_id('Id Álbum', 1, 100)


def pedir_id_foto():
    return pedir_id('Id Foto', 1, 5000)


def pedir_id_todo():
    return pedir_id('Id Tarea', 1, 200)


def pedir_email():
    while True:
        email = input('Email: ').strip()
        if '@' in email and '.' in email.split('@')[-1]:
            return email
        print('Email no válido...\n')


def pedir_completada():
    while True:
        valor = input('¿Completada? (s/n): ').strip().lower()
        if valor in ('s', 'n'):
            return valor == 's'
        print('Ingrese s o n...\n')