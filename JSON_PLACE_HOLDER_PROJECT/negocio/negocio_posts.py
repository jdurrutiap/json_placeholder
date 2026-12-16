# con request, url y prettytable
# .json() si el status code == 200. Else la solicitud no se puede procesar 
# CRUD Post 
# En create recibir los argumentos de cada objeto 
from prettytable import PrettyTable
import requests
from auxiliar import (
    url_post
)

def obtener_posts():
    respuesta = requests.get(url_post)
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.add_column = ['ID', 'USERID', 'TITLE', 'BODY']
        tabla.max_width = {
            "ID" : 3,
            "USERID" : 2,
            "TITLE" : 20,
            "BODY" : 20
        }

        for entidad in datos:
            tabla.add_row([entidad['id'], entidad['userId'],
                           entidad['body'], entidad['title']])

        print(tabla)

    else:
        print("[Alerta!]: Fallo de conexion con la APP")

def obtener_post_id(id):
    respuesta = requests.get(url_post, params={"userId": id})
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ['ID', 'USERID', 'TITLE', 'BODY']
        tabla.max_width = {
            "ID" : 3,
            "USERID" : 2,
            "TITLE" : 20,
            "BODY" : 20
        }

        for entidad in datos:
            tabla.add_row([
                entidad['id'],
                entidad['userId'],
                entidad['title'],
                entidad['body']
            ])

        print(tabla)

def obtener_post_id_post(id):
    respuesta = requests.get(f"{url_post}/{id}")
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ['ID', 'USERID', 'TITLE', 'BODY']
        tabla.max_width = {
            "ID": 3,
            "USERID": 2,
            "TITLE": 20,
            "BODY": 20
        }

        tabla.add_row([
            datos['id'],
            datos['userId'],
            datos['title'],
            datos['body']
        ])

        print(tabla)

    else:
        print("[Alerta!]: Fallo de conexion con la APP")

def subir_posts(userid, title, body):
    subida = {
        'userId' : userid,
        'title' : title,
        'body' : body
    }

    respuesta = requests.post(url_post, json=subida)
    respuesta.raise_for_status()

    tabla = PrettyTable()
    tabla.field_names = ['ID','USERID', 'TITLE', 'BODY']

    if respuesta.status_code in (200, 201):
        creado = respuesta.json()
        nuevo_id = creado.get('id', '-')
        tabla.add_row([nuevo_id, subida['userId'], subida['title'], subida['body']])
        print("Post Creado!".center(80))
        print(f"{"===" * len(subida)}\n".center(80))
        print(tabla)

def editar_post(id, title, body):
    respuesta = requests.get(f"{url_post}/{id}")
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        id_post = datos["id"]

        payload = {
            "id" : id_post,
            "userId" : datos["userId"],
            "title" : title,
            "body" : body
        }

        respuesta_nueva = requests.put(f"{url_post}/{id_post}", json=payload)
        respuesta_nueva.raise_for_status()

        if respuesta_nueva.status_code == 200:
            actualizado = respuesta_nueva.json()
            tabla = PrettyTable()
            tabla.field_names = ["ID", "USERID", "TITLE", "BODY"]
            tabla.max_width = {
                "ID" : 3,
                "USERID" : 2,
                "TITLE" : 20,
                "BODY" : 20
            } 

            tabla.add_row([
                actualizado.get("id", id_post),
                actualizado.get("userId", datos["userId"]),
                actualizado.get("title", title),
                actualizado.get("body", body)
            ])

            print(tabla)
            print("Post Actualizado!".center(80))
            print(f"{'=' * 10}".center(80))
            return actualizado

        else: 
            print("[Alerta!]: Fallo de conexion con la APP")

    else:
        print("[Alerta!]: Fallo de conexion con la APP")

def eliminar_post(id):
    consulta = requests.get(f"{url_post}/{id}", timeout=10)

    if consulta.status_code == 404:
        print(f"[Alerta!]: no existe un post con ID {id}.")
        return False

    consulta.raise_for_status()

    if consulta.status_code == 200:
        respuesta = requests.delete(f"{url_post}/{id}", timeout=10)
        respuesta.raise_for_status()

        if respuesta.status_code in (200, 204):
            print(f"Post con ID {id} eliminado correctamente")
            return True

        else:
            print("[Alerta!]: Fallo de conexion con la APP")
            return False

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return False



   
