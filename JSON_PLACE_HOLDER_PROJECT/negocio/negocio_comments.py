from prettytable import PrettyTable
import requests
from auxiliar import (
    url_comments
)

def obtener_comments():
    respuesta = requests.get(url_comments)
    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ['ID', 'POSTID', 'NAME', 'EMAIL', 'BODY']
        tabla.max_width = {
            'ID' : 4,
            'POSTID' : 6,
            'NAME' : 18,
            'EMAIL' : 22,
            'BODY' : 25
        }

        for entidad in datos:
            tabla.add_row([
                entidad['id'],
                entidad['postId'],
                entidad['name'],
                entidad['email'],
                entidad['body']
            ])

        print(tabla)
        return datos

    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None

def obtener_comment_id(id):
    respuesta = requests.get(f"{url_comments}/{id}")
    

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe un comentario con el ID {id}")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ['ID', 'POSTID', 'NAME', 'EMAIL', 'BODY']
        tabla.max_width = {
            'ID' : 4,
            'POSTID' : 6,
            'NAME' : 18,
            'EMAIL' : 22,
            'BODY' : 25
        }

        tabla.add_row([
            datos['id'],
            datos['postId'],
            datos['name'],
            datos['email'],
            datos['body']
        ])

        print(tabla)
        return datos
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
        return None

def subir_comments(postid, name, email, body):
    payload = {
        "postId" : int(postid),
        "name" : name,
        "email" : email,
        "body" : body
    }

    respuesta = requests.post(url_comments, json=payload)
    respuesta.raise_for_status()

    if respuesta.status_code in (200, 201):
        datos = respuesta.json()
        tabla = PrettyTable()
        tabla.field_names = ['ID', 'POSTID', 'NAME', 'EMAIL', 'BODY']
        tabla.max_width = {
            'ID' : 4,
            'POSTID' : 6,
            'NAME' : 18,
            'EMAIL' : 22,
            'BODY' : 25
        }

        tabla.add_row([
            datos.get("id", "-"),
            datos.get("postId", postid),
            datos.get("name", name),
            datos.get("email", email),
            datos.get("body", body)
        ])

        print(tabla)
        return datos

    else: 
        print("[Alerta!]: Fallo de conexion con la APP")
        return None

def editar_comment(id, name, email, body):
    respuesta = requests.get(f"{url_comments}/{id}")

    if respuesta.status_code == 404:
        print(f"[Alerta!]: No existe un comentario con el ID {id}")
        return None

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        datos = respuesta.json()
        id_comment = datos['id']
        payload = {
            "id": id_comment,
            "postId" : datos['postId'],
            "name" : name,
            "email" : email,
            "body" : body
        }

        respuesta_nueva = requests.put(f"{url_comments}/{id_comment}", json=payload)
        respuesta_nueva.raise_for_status()

        if respuesta_nueva.status_code == 200:
            datos_nuevos = respuesta_nueva.json()
            tabla = PrettyTable()
            tabla.field_names = ['ID', 'POSTID', 'NAME', 'EMAIL', 'BODY']
            tabla.max_width = {
                'ID' : 4,
                'POSTID' : 6,
                'NAME' : 18,
                'EMAIL' : 22,
                'BODY' : 25
            }

            tabla.add_row([
                datos_nuevos.get("id", id_comment),
                datos_nuevos.get("posstId", datos['postId']),
                datos_nuevos.get("name", name),
                datos_nuevos.get("email", email),
                datos_nuevos.get("body", body)
            ])

            print(tabla)
            return datos_nuevos
        
        else:
            print("[Alerta!]: Fallo de Conexion con la APP")
            return None

def eliminar_comment(id):
    respuesta = requests.get(f"{url_comments}/{id}")

    respuesta.raise_for_status()

    if respuesta.status_code == 200:
        respuesta_nueva = requests.delete(f"{url_comments}/{id}")
        respuesta_nueva.raise_for_status()

        if respuesta_nueva.status_code in (200, 204):
            print(f"Comentario con ID {id} eliminado correctamente")
            return True

        else: 
            print("[Alerta!]: Fallo de conexion con la APP")
    else:
        print("[Alerta!]: Fallo de conexion con la APP")
