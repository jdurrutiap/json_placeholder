from peewee import (Model,
                    AutoField,
                    CharField,
                    ForeignKeyField)
from datos.modelos.geo import Geo
from datos.conexion import conectar

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Address(BaseModel):
    id = AutoField()
    street = CharField(max_length=50)
    suite = CharField(max_length=25)
    city = CharField(max_length=50)
    zipcode = CharField(max_length=20)
    geo = ForeignKeyField(column_name='geo', field='id', model=Geo)

    class Meta:
        table_name = 'addresses'