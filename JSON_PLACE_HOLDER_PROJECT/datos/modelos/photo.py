from peewee import (Model,
                    AutoField,
                    ForeignKeyField,
                    CharField)
from datos.conexion import conectar
from datos.modelos.album import Album

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Photo(BaseModel):
    albumId = ForeignKeyField(column_name='albumId', field_name='id', model=Album)
    id = AutoField()
    title = CharField(max_length=50)
    url = CharField(max_length=2048)
    thumbnaillUrl = CharField(max_length=2048)

    class Meta:
        table_name = 'photos'