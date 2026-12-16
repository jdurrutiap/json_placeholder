from peewee import (Model,
                    AutoField,
                    TextField,
                    ForeignKeyField)
from datos.conexion import conectar
from datos.modelos.user import User

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Post(BaseModel):
    userId = ForeignKeyField(column_name='userId', field_name='id', model=User)
    id = AutoField()
    title = TextField()
    body = TextField()

    class Meta:
        table_name = 'posts'