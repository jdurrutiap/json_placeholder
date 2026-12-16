import requests
from prettytable import PrettyTable
from auxiliar import url_todos


def obtener_todos():
    respuesta = requests.get(url_todos, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "USERID", "TITLE", "COMPLETED"]
        tabla.max_width = {
            "ID": 4,
            "USERID": 8,
            "TITLE": 40,
            "COMPLETED": 10,
        }

        for entidad in datos:
            tabla.add_row([
                entidad["id"],
                entidad["userId"],
                entidad["title"],
                entidad["completed"],
            ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def obtener_todo_id(id):
    respuesta = requests.get(f"{url_todos}/{id}", timeout=10)

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe un que hacer con el ID {id}.")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "USERID", "TITLE", "COMPLETED"]
        tabla.max_width = {
            "ID": 4,
            "USERID": 8,
            "TITLE": 40,
            "COMPLETED": 10,
        }

        tabla.add_row([
            datos["id"],
            datos["userId"],
            datos["title"],
            datos["completed"],
        ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def subir_todos(user_id, title, completed=False):
    payload = {
        "userId": int(user_id),
        "title": title,
        "completed": bool(completed),
    }

    respuesta = requests.post(url_todos, json=payload, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code in (200, 201):
        creado = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "USERID", "TITLE", "COMPLETED"]
        tabla.max_width = {
            "ID": 4,
            "USERID": 8,
            "TITLE": 40,
            "COMPLETED": 10,
        }

        tabla.add_row([
            creado.get("id", "-"),
            creado.get("userId", int(user_id)),
            creado.get("title", title),
            creado.get("completed", bool(completed)),
        ])

        print(tabla)
        return creado

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def editar_todo(id, title, completed):
    consulta = requests.get(f"{url_todos}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe un que hacer con el ID {id}.")
        return None

    consulta.raise_for_status()

    if consulta.status_code == 200:
        actual = consulta.json()
        id_todo = actual["id"]
        payload = {
            "id": id_todo,
            "userId": actual["userId"],
            "title": title,
            "completed": bool(completed),
        }

        respuesta = requests.put(f"{url_todos}/{id_todo}", json=payload, timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code == 200:
            actualizado = respuesta.json()
            tabla = PrettyTable()
            tabla.field_names = ["ID", "USERID", "TITLE", "COMPLETED"]
            tabla.max_width = {
                "ID": 4,
                "USERID": 8,
                "TITLE": 40,
                "COMPLETED": 10,
            }

            tabla.add_row([
                actualizado.get("id", id_todo),
                actualizado.get("userId", actual["userId"]),
                actualizado.get("title", title),
                actualizado.get("completed", bool(completed)),
            ])

            print(tabla)
            return actualizado

        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return None

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None

def editar_todo_completado(id, completed):
    respuesta = requests.get(f"{url_todos}/{id}", timeout=10)

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe un todo con el ID {id}.")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        actual = respuesta.json()
        id_todo = actual["id"]

        payload = {
            "id": id_todo,
            "userId": actual["userId"],
            "title": actual["title"],
            "completed": bool(completed),
        }

        respuesta_nueva = requests.put(f"{url_todos}/{id_todo}", json=payload, timeout=10)
        respuesta_nueva.raise_for_status()

        if respuesta_nueva.status_code == 200:
            actualizado = respuesta_nueva.json()
            tabla = PrettyTable()
            tabla.field_names = ["ID", "USERID", "TITLE", "COMPLETED"]
            tabla.max_width = {
                "ID": 4,
                "USERID": 8,
                "TITLE": 40,
                "COMPLETED": 10,
            }

            tabla.add_row([
                actualizado.get("id", id_todo),
                actualizado.get("userId", actual["userId"]),
                actualizado.get("title", actual["title"]),
                actualizado.get("completed", bool(completed)),
            ])

            print(tabla)
            print("Estado del Que hacer Actualizado!".center(80))
            print(f"{'=' * 10}".center(80))
            return actualizado

    print("[Alerta!]: Fallo de conexion con la APP")
    return None

def eliminar_todo(id):
    consulta = requests.get(f"{url_todos}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe un todo con el ID {id}.")
        return False

    consulta.raise_for_status()

    if consulta.status_code == 200:
        respuesta = requests.delete(f"{url_todos}/{id}", timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code in (200, 204):
            print(f"Que hacer con ID {id} eliminado correctamente")
            return True

        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return False

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return False