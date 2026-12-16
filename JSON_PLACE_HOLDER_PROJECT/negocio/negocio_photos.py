import requests
from prettytable import PrettyTable
from auxiliar import url_photos


def obtener_photos():
    respuesta = requests.get(url_photos, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "ALBUMID", "TITLE", "URL", "THUMBNAILURL"]
        tabla.max_width = {
            "ID": 4,
            "ALBUMID": 8,
            "TITLE": 24,
            "URL": 24,
            "THUMBNAILURL": 24,
        }

        for entidad in datos:
            tabla.add_row([
                entidad["id"],
                entidad["albumId"],
                entidad["title"],
                entidad["url"],
                entidad["thumbnailUrl"],
            ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def obtener_photo_id(id):
    respuesta = requests.get(f"{url_photos}/{id}", timeout=10)

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe una photo con el ID {id}.")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "ALBUMID", "TITLE", "URL", "THUMBNAILURL"]
        tabla.max_width = {
            "ID": 4,
            "ALBUMID": 8,
            "TITLE": 24,
            "URL": 24,
            "THUMBNAILURL": 24,
        }

        tabla.add_row([
            datos["id"],
            datos["albumId"],
            datos["title"],
            datos["url"],
            datos["thumbnailUrl"],
        ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def subir_photos(album_id, title, url, thumbnail_url):
    payload = {
        "albumId": int(album_id),
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }

    respuesta = requests.post(url_photos, json=payload, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code in (200, 201):
        creado = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "ALBUMID", "TITLE", "URL", "THUMBNAILURL"]
        tabla.max_width = {
            "ID": 4,
            "ALBUMID": 8,
            "TITLE": 24,
            "URL": 24,
            "THUMBNAILURL": 24,
        }

        tabla.add_row([
            creado.get("id", "-"),
            creado.get("albumId", int(album_id)),
            creado.get("title", title),
            creado.get("url", url),
            creado.get("thumbnailUrl", thumbnail_url),
        ])

        print(tabla)
        return creado

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def editar_photo(id, title, url, thumbnail_url):
    respuesta = requests.get(f"{url_photos}/{id}")
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        id_photo = datos["id"]

        payload = {
            "id": id_photo,
            "albumId": datos["albumId"],
            "title": title,
            "url": url,
            "thumbnailUrl": thumbnail_url,
        }

        respuesta_nueva = requests.put(f"{url_photos}/{id_photo}", json=payload)
        respuesta_nueva.raise_for_status()

        if respuesta_nueva.status_code == 200:
            actualizado = respuesta_nueva.json()
            tabla = PrettyTable()
            tabla.field_names = ["ID", "ALBUMID", "TITLE", "URL", "THUMBNAILURL"]
            tabla.max_width = {
                "ID": 4,
                "ALBUMID": 8,
                "TITLE": 20,
                "URL": 24,
                "THUMBNAILURL": 24,
            }

            tabla.add_row([
                actualizado.get("id", id_photo),
                actualizado.get("albumId", datos["albumId"]),
                actualizado.get("title", title),
                actualizado.get("url", url),
                actualizado.get("thumbnailUrl", thumbnail_url),
            ])

            print(tabla)
            print("Foto Actualizada!".center(80))
            print(f"{'=' * 10}".center(80))
            return actualizado
        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return None
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None

def eliminar_photo(id):
    consulta = requests.get(f"{url_photos}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe una photo con el ID {id}.")
        return False

    consulta.raise_for_status()

    if consulta.status_code == 200:
        respuesta = requests.delete(f"{url_photos}/{id}", timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code in (200, 204):
            print(f"Foto con ID {id} eliminada correctamente")
            return True

        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return False

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return False