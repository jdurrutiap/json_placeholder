import requests
from prettytable import PrettyTable
from auxiliar import url_albums


def obtener_albums():
    respuesta = requests.get(url_albums, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "USERID", "TITLE"]
        tabla.max_width = {
            "ID": 4,
            "USERID": 8,
            "TITLE": 40,
        }

        for entidad in datos:
            tabla.add_row([
                entidad["id"],
                entidad["userId"],
                entidad["title"],
            ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def obtener_album_id(id):
    respuesta = requests.get(f"{url_albums}/{id}", timeout=10)

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe un album con el ID {id}.")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "USERID", "TITLE"]
        tabla.max_width = {
            "ID": 4,
            "USERID": 8,
            "TITLE": 40,
        }

        tabla.add_row([
            datos["id"],
            datos["userId"],
            datos["title"],
        ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def subir_albums(user_id, title):
    payload = {
        "userId": int(user_id),
        "title": title,
    }

    respuesta = requests.post(url_albums, json=payload, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code in (200, 201):
        creado = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "USERID", "TITLE"]
        tabla.max_width = {
            "ID": 4,
            "USERID": 8,
            "TITLE": 40,
        }

        tabla.add_row([
            creado.get("id", "-"),
            creado.get("userId", int(user_id)),
            creado.get("title", title),
        ])

        print(tabla)
        return creado

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def editar_album(id, title):
    consulta = requests.get(f"{url_albums}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe un album con el ID {id}.")
        return None

    consulta.raise_for_status()

    if consulta.status_code == 200:
        actual = consulta.json()
        id_album = actual["id"]
        payload = {
            "id": id_album,
            "userId": actual["userId"],
            "title": title,
        }

        respuesta = requests.put(f"{url_albums}/{id_album}", json=payload, timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code == 200:
            actualizado = respuesta.json()
            tabla = PrettyTable()
            tabla.field_names = ["ID", "USERID", "TITLE"]
            tabla.max_width = {
                "ID": 4,
                "USERID": 8,
                "TITLE": 40,
            }

            tabla.add_row([
                actualizado.get("id", id_album),
                actualizado.get("userId", actual["userId"]),
                actualizado.get("title", title),
            ])

            print(tabla)
            return actualizado

        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return None

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def eliminar_album(id):
    consulta = requests.get(f"{url_albums}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe un album con el ID {id}.")
        return False

    consulta.raise_for_status()

    if consulta.status_code == 200:
        respuesta = requests.delete(f"{url_albums}/{id}", timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code in (200, 204):
            print(f"Album con ID {id} eliminado correctamente")
            return True

        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return False

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return False