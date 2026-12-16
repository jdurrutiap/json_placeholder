from negocio import (
    subir_albums,
    editar_album,
    obtener_album_id,
    eliminar_album,
)


def crear_album():
    print("Crear Album".center(80))
    print(f"{'=' * 10}".center(80))

    userid = title = ""

    while userid == "":
        userid = input("Ingresa el ID de Usuario [1-10]:\n")
        if userid == "":
            print("Debes ingresar un ID de User!")

    while title == "":
        title = input("Ingrese Titulo del Album:\n")
        if title == "":
            print("Debes ingresar un titulo!")

    userid = int(userid)
    resultado = subir_albums(userid, title)
    return resultado


def pedir_id_usuario_album():
    print("Buscar Album por ID".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID de Usuario [1-10]:\n")
        if id == "":
            print("Debes ingresar un ID de User!")

    id = int(id)
    resultado = obtener_album_id(id)
    return resultado


def pedir_id_album():
    print("Buscar Album por ID de ALBUM".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID del Album [1-100]:\n")
        if id == "":
            print("Debes ingresar un ID de ALBUM!")

    id = int(id)
    return int(id)


def modificar_album():
    print("Modificar Album".center(80))
    print(f"{'=' * 10}".center(80))

    album_id = pedir_id_album()

    title = input("Ingresa el Nuevo Titulo: ").strip()

    editar_album(album_id, title)


def borrar_album():
    print("Eliminar Album".center(80))
    print(f"{'=' * 10}".center(80))

    album_id = pedir_id_album()

    if album_id is not None:
        eliminar_album(album_id)
    else:
        print("[Alerta!]: ID de Album Invalido")