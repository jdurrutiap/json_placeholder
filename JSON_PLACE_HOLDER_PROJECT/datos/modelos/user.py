from peewee import (Model,
                    AutoField,
                    CharField,
                    ForeignKeyField)
from datos.conexion import conectar
from datos.modelos.address import Address
from datos.modelos.company import Company

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=50)
    username = CharField(max_length=25)
    email = CharField(max_length=255)
    address = ForeignKeyField(column_name='address', field='id', model=Address)
    phone = CharField(max_length=20)
    website = CharField(max_length=2048)
    company = ForeignKeyField(column_name='company', field='id', model=Company)

    class Meta:
        table_name = 'companies'