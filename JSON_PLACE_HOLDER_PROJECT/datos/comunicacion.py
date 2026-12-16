from peewee import Model
from datos.conexion import conectar

def comunicacion():
    base_datos = conectar()

    class BaseModel(Model):
        class Meta:
            database = base_datos

    return BaseModel
        