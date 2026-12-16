from negocio import (
    subir_todos,
    editar_todo,
    obtener_todo_id,
    eliminar_todo,
    editar_todo_completado
)


def pedir_completed():
    completed = ""
    while completed not in ("s", "n"):
        completed = input("Esta completado? (s/n):\n").strip().lower()
        if completed not in ("s", "n"):
            print("Debes ingresar 's' para si o 'n' para no!")
    return completed == "s"

def cambiar_estado_todo():
    print("Cambiar Estado de Que hacer".center(80))
    print(f"{'=' * 10}".center(80))

    todo_id = ""
    while todo_id == "":
        todo_id = input("Ingresa el ID del Todo [1-200]:\n").strip()
        if todo_id == "":
            print("Debes ingresar un ID de TODO!")

    todo_id = int(todo_id)
    estado = pedir_completed()

    return editar_todo_completado(todo_id, estado)


def crear_todo():
    print("Crear Todo".center(80))
    print(f"{'=' * 10}".center(80))

    userid = title = ""

    while userid == "":
        userid = input("Ingresa el ID de Usuario [1-10]:\n")
        if userid == "":
            print("Debes ingresar un ID de User!")

    while title == "":
        title = input("Ingrese Titulo del Que hacer:\n")
        if title == "":
            print("Debes ingresar un titulo!")

    completed = pedir_completed()

    userid = int(userid)
    resultado = subir_todos(userid, title, completed)
    return resultado


def pedir_id_usuario_todo():
    print("Buscar Que hacer por ID".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID de Usuario [1-10]:\n")
        if id == "":
            print("Debes ingresar un ID de User!")

    id = int(id)
    resultado = obtener_todo_id(id)
    return resultado


def pedir_id_todo():
    print("Buscar Que hacer por ID de Que hacer".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID del Que hacer [1-200]:\n")
        if id == "":
            print("Debes ingresar un ID de Que hacer!")

    id = int(id)
    return int(id)


def modificar_todo():
    print("Modificar Que hacer".center(80))
    print(f"{'=' * 10}".center(80))

    todo_id = pedir_id_todo()

    title = input("Ingresa el Nuevo Titulo: ").strip()
    completed = pedir_completed()

    editar_todo(todo_id, title, completed)


def borrar_todo():
    print("Eliminar Todo".center(80))
    print(f"{'=' * 10}".center(80))

    todo_id = pedir_id_todo()

    if todo_id is not None:
        eliminar_todo(todo_id)
    else:
        print("[Alerta!]: ID de Todo Invalido")