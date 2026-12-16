from presentacion.menu_app import cargar_menu_principal

from presentacion.presentacion_post import (
    crear_post,
    pedir_id,
    modificar_post,
    borrar_post
)

from presentacion.presentacion_comments import (
    crear_comment,
    pedir_id_post_comment,
    pedir_id_comment,
    modificar_comment,
    borrar_comment
)

from presentacion.presentacion_albums import (
    crear_album,
    pedir_id_album,
    pedir_id_usuario_album,
    modificar_album,
    borrar_album
)

from presentacion.presentacion_photos import (
    crear_photo,
    pedir_id_album_photo,
    pedir_id_photo,
    modificar_photo,
    borrar_photo
)

from presentacion.presentacion_todos import (
    crear_todo,
    pedir_completed,
    pedir_id_todo,
    pedir_id_usuario_todo,
    modificar_todo,
    borrar_todo,
    cambiar_estado_todo
)

from presentacion.presentacion_users import (
    pedir_id_user,
    crear_usuario,
    modificar_usuario,
    borrar_usuario
)

                            