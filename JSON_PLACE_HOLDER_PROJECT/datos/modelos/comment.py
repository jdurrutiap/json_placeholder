from peewee import (Model,
                    ForeignKeyField,
                    AutoField,
                    CharField,
                    TextField)
from datos.conexion import conectar
from datos.modelos.post import Post

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Comment(BaseModel):
    postId = ForeignKeyField(column_name='postId', field_name='id', model=Post)
    id = AutoField()
    name = CharField(max_length=50)
    email = CharField(max_length=255)
    body = TextField

    class Meta:
        table_name = 'comments'

