from datetime import datetime
from peewee import (
    CharField,
    TextField,
    FloatField,
    IntegerField,
    DateField,
    DateTimeField,
    ForeignKeyField,
)
from datos.conexion import BaseModel, db, conectar_bd, cerrar_bd


class Usuario(BaseModel):
    nombre = CharField(max_length=100)
    email = CharField(max_length=120, unique=True)
    password_hash = CharField(max_length=255)
    rol = CharField(max_length=20, default="cliente")

    class Meta:
        table_name = "usuarios"


class Destino(BaseModel):
    nombre = CharField(max_length=100, unique=True)
    pais = CharField(max_length=60, default="Chile")
    descripcion = TextField()
    actividades = TextField()
    costo_base = FloatField()

    class Meta:
        table_name = "destinos"


class PaqueteTuristico(BaseModel):
    nombre = CharField(max_length=120)
    destino = ForeignKeyField(Destino, backref="paquetes", on_delete="CASCADE")
    fecha_inicio = DateField()
    fecha_fin = DateField()
    precio_total = FloatField()
    cupos_disponibles = IntegerField()

    class Meta:
        table_name = "paquetes_turisticos"


class Reserva(BaseModel):
    usuario = ForeignKeyField(Usuario, backref="reservas", on_delete="CASCADE")
    paquete = ForeignKeyField(PaqueteTuristico, backref="reservas", on_delete="CASCADE")
    cantidad_personas = IntegerField(default=1)
    total_pagado = FloatField()
    estado = CharField(max_length=20, default="Confirmada")
    fecha_reserva = DateTimeField(default=datetime.now)

    class Meta:
        table_name = "reservas"


def inicializar_tablas():
    conectar_bd()
    db.create_tables([Usuario, Destino, PaqueteTuristico, Reserva], safe=True)
    cerrar_bd()


if __name__ == "__main__":
    try:
        inicializar_tablas()
        print("Tablas creadas correctamente en MySQL.")
    except Exception as error:
        print(f"Error al crear tablas: {error}")