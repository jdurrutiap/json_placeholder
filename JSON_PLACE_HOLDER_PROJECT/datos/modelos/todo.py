from peewee import (Model,
                    AutoField,
                    ForeignKeyField,
                    CharField,
                    BooleanField,
                    SQL)
from datos.conexion import conectar
from datos.modelos.user import User

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Todo(BaseModel):
    userId = ForeignKeyField(column_name='userId', field_name='id', model=User)
    id = AutoField()
    tilte = CharField(max_length=50)
    completed = BooleanField(constraints=[SQL('DEFAULT 1')])

    class Meta:
        table_name = 'todos'