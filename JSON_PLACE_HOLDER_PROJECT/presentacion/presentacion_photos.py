from negocio import (
    subir_photos,
    editar_photo,
    obtener_photo_id,
    eliminar_photo,
)


def crear_photo():
    print("Crear Foto".center(80))
    print(f"{'=' * 10}".center(80))

    albumid = title = url = thumbnail_url = ""

    while albumid == "":
        albumid = input("Ingresa el ID del Album [1-100]:\n")
        if albumid == "":
            print("Debes ingresar un ID de Album!")

    while title == "":
        title = input("Ingrese Titulo de la Photo:\n")
        if title == "":
            print("Debes ingresar un titulo!")

    while url == "":
        url = input("Ingrese URL de la Photo:\n")
        if url == "":
            print("Debes ingresar una URL!")

    while thumbnail_url == "":
        thumbnail_url = input("Ingrese URL del Thumbnail:\n")
        if thumbnail_url == "":
            print("Debes ingresar una URL de Thumbnail!")

    albumid = int(albumid)
    resultado = subir_photos(albumid, title, url, thumbnail_url)
    return resultado


def pedir_id_album_photo():
    print("Buscar Foto por ID de Album".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID del Album [1-100]:\n")
        if id == "":
            print("Debes ingresar un ID de Album!")

    id = int(id)
    resultado = obtener_photo_id(id)
    return resultado


def pedir_id_photo():
    print("Buscar Foto por ID de Foto".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""

    while id == "":
        id = input("Ingresa el ID de la Foto [1-5000]:\n")
        if id == "":
            print("Debes ingresar un ID de Foto!")

    id = int(id)
    obtener_photo_id(id)
    return id


def modificar_photo():
    print("Modificar Foto".center(80))
    print(f"{'=' * 10}".center(80))

    photo_id = pedir_id_photo()

    title = input("Ingresa el Nuevo Titulo: ").strip()
    url = input("Ingresa la nueva URL: ").strip()
    thumbnail_url = input("Ingresa la nueva URL del Thumbnail: ").strip()

    editar_photo(photo_id, title, url, thumbnail_url)


def borrar_photo():
    print("Eliminar Foto".center(80))
    print(f"{'=' * 10}".center(80))

    photo_id = pedir_id_photo()

    if photo_id is not None:
        eliminar_photo(photo_id)
    else:
        print("[Alerta!]: ID de Foto Invalido")