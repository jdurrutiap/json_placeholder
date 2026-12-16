from peewee import (Model,
                    AutoField,
                    CharField,
                    TextField)
from datos.conexion import conectar

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Company(BaseModel):
    id = AutoField
    name = CharField(max_length=50)
    catchPhrase = CharField(max_length=255)
    bs = TextField

    class Meta:
        table_name = 'companies'
