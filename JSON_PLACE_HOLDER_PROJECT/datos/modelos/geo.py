from peewee import (Model,
                    AutoField,
                    DecimalField)
from datos.conexion import conectar

base_datos = conectar()

class BaseModel(Model):
    class Meta:
        database = base_datos

class Geo(BaseModel):
    id = AutoField(primary_key=True)
    lat = DecimalField(max_digits=10, decimal_places=4)
    lng = DecimalField(max_digits=10, decimal_places=4)

    class Meta:
        table_name = 'geos'