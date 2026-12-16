from peewee import (AutoField,
                    CharField,
                    ForeignKeyField)
from datos.comunicacion import comunicacion
from datos.modelos.user import User

class Album(comunicacion()):
    userId = ForeignKeyField(column_name='userId', field_name='id', model=User)
    id = AutoField()
    title = CharField(max_length=50)

    class Meta:
        table_name = 'albums'