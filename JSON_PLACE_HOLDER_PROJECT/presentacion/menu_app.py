# Llamar diccionarios de menu desde auxiliares
# Hacerlo mediante funciones
from auxiliar import (
    nombre_app,
    menu_principal
)

def cargar_menu_principal():
    print(f"[Bienvendido a {nombre_app}]".center(80))
    print (f"{'=' * len(nombre_app)}".center(80))

    for opcion, menu in menu_principal.items():
        print(f"[{opcion}] - {menu}")


# Usar match para las opciones de que eliga el usuario 
