from negocio import (
    obtener_posts,
    obtener_photos,
    obtener_albums,
    obtener_todos,
    obtener_comments,
    obtener_users
)
from presentacion import (
    crear_post,
    pedir_id,
    modificar_post,
    borrar_post,
    crear_comment,
    pedir_id_post_comment,
    pedir_id_comment,
    modificar_comment,
    borrar_comment,
    crear_album,
    pedir_id_album,
    pedir_id_usuario_album,
    modificar_album,
    borrar_album,
    crear_photo,
    pedir_id_album_photo,
    pedir_id_photo,
    modificar_photo,
    borrar_photo,
    crear_todo,
    cambiar_estado_todo,
    pedir_id_todo,
    pedir_id_usuario_todo,
    modificar_todo,
    borrar_todo,
    cargar_menu_principal,
    pedir_id_user,
    crear_usuario,
    modificar_usuario,
    borrar_usuario
)
from auxiliar import (
    menu_post,
    menu_photos,
    menu_albums,
    menu_quehaceres,
    menu_comentarios,
    menu_usuario
)

def menu_post_main():
    for numero, opcion in menu_post.items():
        print(f"[{numero}] - {opcion}")

def menu_fotos_main():
    for numero, opcion in menu_photos.items():
        print(f"[{numero}] - {opcion}")

def menu_albums_main():
    for numero, opcion in menu_albums.items():
        print(f"[{numero}] - {opcion}")

def menu_quehaceres_main():
    for numero, opcion in menu_quehaceres.items():
        print(f"[{numero}] - {opcion}")

def menu_comentarios_main():
    for numero, opcion in menu_comentarios.items():
        print(f"[{numero}] - {opcion}")

def menu_usuarios_main():
    for numero, opcion in menu_usuario.items():
        print(f"[{numero}] - {opcion}")



cargar_menu_principal()

flag = True 
while flag:
    decision = input("Seleccione una opcion:\n")

    match decision:
        case '1':
            menu_post_main()
            flag_post = True
            while flag_post:
                decision = input("Seleccione una opcion:\n")

                match decision:
                    case "1": 
                        obtener_posts()
                        menu_post_main()
                    case "2":
                        pedir_id()
                        menu_post_main()
                    case "3":
                        crear_post()
                        menu_post_main()
                    case "4":
                        modificar_post()
                        menu_post_main()
                    case "5": 
                        borrar_post()
                        menu_post_main()
                    case "0":
                        print("Volviendo...")
                        cargar_menu_principal()
                        flag_post = False
                    case _:
                        print("Opcion Invalida...")
                        menu_post_main()
        case '2':
            menu_fotos_main()
            flag_fotos = True
            while flag_fotos:
                decision = input("Seleccione una opcion:\n")

                match decision:
                    case '1':
                        obtener_photos()
                        menu_fotos_main()
                    case '2':
                        pedir_id_photo()
                        menu_fotos_main()
                    case '3':
                        crear_photo()
                        menu_fotos_main()
                    case '4':
                        modificar_photo()
                        menu_fotos_main()
                    case '5':
                        borrar_photo()
                        menu_fotos_main()
                    case '0':
                        print("Volviendo...")
                        cargar_menu_principal()
                        flag_fotos = False
                    case _:
                        print("Opcion Invalida...")
                        menu_fotos_main()
        case '3':
            menu_albums_main()
            flag_album = True
            while flag_album:
                decision = input("Seleccione una opcion:\n")

                match decision:
                    case '1':
                        obtener_albums()
                        menu_albums_main()
                    case '2':
                        pedir_id_usuario_album()
                        menu_albums_main()
                    case '3':
                        crear_album()
                        menu_albums_main()
                    case '4':
                        modificar_album()
                        menu_albums_main()
                    case '5':
                        borrar_album()
                        menu_albums_main()
                    case '0':
                        print("Volviendo...")
                        cargar_menu_principal()
                        flag_album = False
                    case _:
                        print("Opcion Invalida...")
                        menu_albums_main()
        case '4':
            menu_quehaceres_main()
            flag_quehacer = True
            while flag_quehacer:

                decision = input("Seleccione una opcion:\n")

                match decision:
                    case '1':
                        obtener_todos()
                        menu_quehaceres_main()
                    case '2':
                        pedir_id_usuario_todo()
                        menu_quehaceres_main()
                    case '3':
                        crear_todo()
                        menu_quehaceres_main()
                    case '4':
                        modificar_todo()
                        menu_quehaceres_main()
                    case '5':
                        cambiar_estado_todo()
                        menu_quehaceres_main()
                    case '6':
                        borrar_todo()
                        menu_quehaceres_main()
                    case '0':
                        print("Volviendo...")
                        cargar_menu_principal()
                        flag_quehacer = False
                    case _:
                        print("Opcion Invalida...")
                        menu_quehaceres_main()
        case '5':
            menu_comentarios_main()
            flag_comentarios = True
            while flag_comentarios:

                decision = input("Seleccione una opcion:\n")

                match decision:
                    case '1':
                        obtener_comments()
                        menu_comentarios_main()
                    case '2':
                        pedir_id_post_comment()
                        menu_comentarios_main()
                    case '3':
                        crear_comment()
                        menu_comentarios_main()
                    case '4':
                        modificar_comment()
                        menu_comentarios_main()
                    case '5':
                        borrar_comment()
                        menu_comentarios_main()
                    case '0':
                        print("Volviendo...")
                        cargar_menu_principal()
                        flag_comentarios = False
                    case _:
                        print("Opcion Invalida...")
                        menu_comentarios_main()
        case '6':
            menu_usuarios_main()
            flag_usuario = True
            while flag_usuario:

                decision = input("Seleccione una opcion:\n")

                match decision:
                    case '1': 
                        obtener_users()
                        menu_usuarios_main()
                    case '2':
                        pedir_id_user()
                        menu_usuarios_main() 
                    case '3':
                        crear_usuario()
                        menu_usuarios_main()
                    case '4':
                        modificar_usuario()
                        menu_usuarios_main()
                    case '5':
                        borrar_usuario()
                        menu_usuarios_main()
                    case '0':
                        print("Volviendo...")
                        cargar_menu_principal()
                        flag_usuario = False
                    case _:
                        print("Opcion Invalida...")
                        menu_usuarios_main()
        case '0':
            print("Adios!")
            flag = False
        case _:
            print("Opcion Invalida...")      



