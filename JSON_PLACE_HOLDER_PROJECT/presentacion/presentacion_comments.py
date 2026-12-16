from negocio import (
    subir_comments,
    editar_comment,
    obtener_comment_id,
    eliminar_comment,
)


def crear_comment():
    print("Crear Comment".center(80))
    print(f"{'=' * 10}".center(80))

    postid = name = email = body = ""

    while postid == "":
        postid = input("Ingresa el ID del Post [1-100]:\n")
        if postid == "":
            print("Debes ingresar un ID de Post!")

    while name == "":
        name = input("Ingrese Nombre del Comment:\n")
        if name == "":
            print("Debes ingresar un nombre!")

    while email == "":
        email = input("Ingrese Email del Comment:\n")
        if email == "":
            print("Debes ingresar un email!")

    while body == "":
        body = input("Ingrese descripcion del Comment:\n")
        if body == "":
            print("Debes ingresar una descripcion! ")

    postid = int(postid)
    resultado = subir_comments(postid, name, email, body)
    return resultado


def pedir_id_post_comment():
    print("Buscar Comment por ID".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID del Post [1-100]:\n")
        if id == "":
            print("Debes ingresar un ID de Post!")

    id = int(id)
    resultado = obtener_comment_id(id)
    return resultado


def pedir_id_comment():
    print("Buscar Comment por ID de COMMENT".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID del Comment [1-500]:\n")
        if id == "":
            print("Debes ingresar un ID de COMMENT!")

    id = int(id)
    return int(id)


def modificar_comment():
    print("Modificar Comment".center(80))
    print(f"{'=' * 10}".center(80))

    comment_id = pedir_id_comment()

    name = input("Ingresa el Nuevo Nombre: ").strip()
    email = input("Ingresa el Nuevo Email: ").strip()
    body = input("Ingresa la nueva Descripcion: ").strip()

    editar_comment(comment_id, name, email, body)


def borrar_comment():
    print("Eliminar Comment".center(80))
    print(f"{'=' * 10}".center(80))

    comment_id = pedir_id_comment()

    if comment_id is not None:
        eliminar_comment(comment_id)
    else:
        print("[Alerta!]: ID de Comment Invalido")