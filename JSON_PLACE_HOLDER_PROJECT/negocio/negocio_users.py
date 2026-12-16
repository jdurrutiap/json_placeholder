import requests
from prettytable import PrettyTable
from auxiliar import url_users 


def obtener_users():
    respuesta = requests.get(url_users, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "NAME", "USERNAME", "EMAIL", "PHONE", "WEBSITE"]
        tabla.max_width = {
            "ID": 4,
            "NAME": 20,
            "USERNAME": 15,
            "EMAIL": 24,
            "PHONE": 18,
            "WEBSITE": 18,
        }

        for user in datos:
            tabla.add_row([
                user.get("id", "-"),
                user.get("name", "-"),
                user.get("username", "-"),
                user.get("email", "-"),
                user.get("phone", "-"),
                user.get("website", "-"),
            ])

        print("Listado de Users".center(80))
        print(f"{'=' * 10}".center(80))
        print(tabla)
        return datos
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def obtener_user_id(id):
    respuesta = requests.get(f"{url_users}/{id}", timeout=10)

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe un user con el ID {id}.")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "NAME", "USERNAME", "EMAIL", "PHONE", "WEBSITE"]
        tabla.max_width = {
            "ID": 4,
            "NAME": 20,
            "USERNAME": 15,
            "EMAIL": 24,
            "PHONE": 18,
            "WEBSITE": 18,
        }

        tabla.add_row([
            datos.get("id", id),
            datos.get("name", "-"),
            datos.get("username", "-"),
            datos.get("email", "-"),
            datos.get("phone", "-"),
            datos.get("website", "-"),
        ])

        print("User Encontrado".center(80))
        print(f"{'=' * 10}".center(80))
        print(tabla)
        return datos
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def crear_user(name, username, email, phone="", website=""):
    subida = {
        "name": name,
        "username": username,
        "email": email,
        "phone": phone,
        "website": website,
    }

    respuesta = requests.post(url_users, json=subida, timeout=10)
    respuesta.raise_for_status()

    if respuesta.status_code in (200, 201):
        creado = respuesta.json()
        nuevo_id = creado.get("id", "-")

        tabla = PrettyTable()
        tabla.field_names = ["ID", "NAME", "USERNAME", "EMAIL", "PHONE", "WEBSITE"]
        tabla.max_width = {
            "ID": 4,
            "NAME": 20,
            "USERNAME": 15,
            "EMAIL": 24,
            "PHONE": 18,
            "WEBSITE": 18,
        }

        tabla.add_row([
            nuevo_id,
            creado.get("name", subida["name"]),
            creado.get("username", subida["username"]),
            creado.get("email", subida["email"]),
            creado.get("phone", subida["phone"]),
            creado.get("website", subida["website"]),
        ])

        print("User Creado!".center(80))
        print(f'{"===" * len(subida)}\n'.center(80))
        print(tabla)
        return creado
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def editar_user(id, name, username, email, phone="", website=""):
    consulta = requests.get(f"{url_users}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe un user con el ID {id}.")
        return None

    consulta.raise_for_status()

    if consulta.status_code == 200:
        actual = consulta.json()
        id_user = actual["id"]

        payload = {
            "id": id_user,
            "name": name,
            "username": username,
            "email": email,
            "phone": phone if phone else actual.get("phone", ""),
            "website": website if website else actual.get("website", ""),
        }

        respuesta = requests.put(f"{url_users}/{id_user}", json=payload, timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code == 200:
            actualizado = respuesta.json()
            tabla = PrettyTable()
            tabla.field_names = ["ID", "NAME", "USERNAME", "EMAIL", "PHONE", "WEBSITE"]
            tabla.max_width = {
                "ID": 4,
                "NAME": 20,
                "USERNAME": 15,
                "EMAIL": 24,
                "PHONE": 18,
                "WEBSITE": 18,
            }

            tabla.add_row([
                actualizado.get("id", id_user),
                actualizado.get("name", name),
                actualizado.get("username", username),
                actualizado.get("email", email),
                actualizado.get("phone", payload["phone"]),
                actualizado.get("website", payload["website"]),
            ])

            print("User Actualizado!".center(80))
            print(f"{'=' * 10}".center(80))
            print(tabla)
            return actualizado
        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return None
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None


def eliminar_user(id):
    consulta = requests.get(f"{url_users}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: No existe un user con el ID {id}.")
        return None

    consulta.raise_for_status()

    if consulta.status_code == 200:
        respuesta = requests.delete(f"{url_users}/{id}", timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code in (200, 204):
            print(f"User con ID {id} eliminado correctamente!".center(80))
            print(f"{'=' * 10}".center(80))
            return True
        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return None
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None