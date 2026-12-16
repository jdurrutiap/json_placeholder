from negocio import (
    subir_posts,
    editar_post,
    obtener_post_id,
    eliminar_post
    )

def crear_post():
    print("Crear Post".center(80))
    print(f'{'=' * 10}'.center(80))

    userid = title = body = ""

    while userid == "":
        userid = input("Ingresa el ID de Usuario [1-10]:\n")
        if userid == "":
            print("Debes ingresar un ID de User!")

    while title == "":
        title = input("Ingrese Titulo del Post:\n")
        if title == "":
            print("Debes ingresar un titulo!")

    while body == "":
        body = input("Ingrese descripcion del Post:\n")
        if body == "":
            print("Debes ingresar una descripcion! ")


    userid = int(userid)
    resultado = subir_posts(userid, title, body)

    return resultado

def pedir_id():
    print("Buscar Post por ID de Usuario".center(80))
    print(f'{'=' * 10}'.center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID de Usuario [1-10]:\n")
        if id == "":
            print("Debes ingresar un ID de User!")

    id = int(id)
    resultado = obtener_post_id(id)

    return resultado

def pedir_id_post():
    print("Buscar Post por ID de POST".center(80))
    print(f'{'=' * 10}'.center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID del Post [1-100]:\n")
        if id == "":
            print("Debes ingresar un ID de POST!")

    id = int(id)

    return int(id)

def modificar_post():
    print("Modificar Post".center(80))
    print(f'{'=' * 10}'.center(80))

    post_id = pedir_id_post()

    title = input("Ingresa el Nuevo Titulo: ").strip()
    body = input("Ingresa la nueva Descripcion: ").strip()


    editar_post(post_id, title, body)

def borrar_post():
    print("Eliminar Post".center(80))
    print(f"{'=' * 10}".center(80))

    post_id = pedir_id_post()

    if post_id is not None:
        eliminar_post(post_id)

    else:
        print("[Alerta!]: ID de Post Invalido")

