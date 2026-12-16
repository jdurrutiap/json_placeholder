from negocio import ( 
    crear_user,
    editar_user,
    eliminar_user,
    obtener_user_id,
)


def pedir_id_user():
    print("Buscar User por ID de USER".center(80))
    print(f"{'=' * 10}".center(80))

    id = ""
    while id == "":
        id = input("Ingresa el ID del User [1-10]:\n").strip()
        if id == "":
            print("Debes ingresar un ID de USER!")

    id = int(id)
    obtener_user_id(id)
    return id


def crear_usuario():
    print("Crear Nuevo User".center(80))
    print(f"{'=' * 10}".center(80))

    name = ""
    while name == "":
        name = input("Ingresa el Nombre:\n").strip()
        if name == "":
            print("Debes ingresar un Nombre!")

    username = ""
    while username == "":
        username = input("Ingresa el Username:\n").strip()
        if username == "":
            print("Debes ingresar un Username!")

    email = ""
    while email == "":
        email = input("Ingresa el Email:\n").strip()
        if email == "":
            print("Debes ingresar un Email!")

    phone = input("Ingresa el Telefono:\n").strip()
    website = input("Ingresa el Website:\n").strip()

    return crear_user(name, username, email, phone, website)


def modificar_usuario():
    print("Modificar User".center(80))
    print(f"{'=' * 10}".center(80))

    user_id = pedir_id_user()

    name = ""
    while name == "":
        name = input("Ingresa el Nuevo Nombre:\n").strip()
        if name == "":
            print("Debes ingresar un Nombre!")

    username = ""
    while username == "":
        username = input("Ingresa el Nuevo Username:\n").strip()
        if username == "":
            print("Debes ingresar un Username!")

    email = ""
    while email == "":
        email = input("Ingresa el Nuevo Email:\n").strip()
        if email == "":
            print("Debes ingresar un Email!")

    phone = input("Ingresa el Nuevo Telefono:\n").strip()
    website = input("Ingresa el Nuevo Website:\n").strip()

    return editar_user(user_id, name, username, email, phone, website)


def borrar_usuario():
    print("Eliminar User".center(80))
    print(f"{'=' * 10}".center(80))

    user_id = pedir_id_user()
    return eliminar_user(user_id)