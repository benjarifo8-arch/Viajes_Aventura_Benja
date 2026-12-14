from datos.conexion import db, conectar_bd, cerrar_bd
from datos.modelos import Usuario, Destino, PaqueteTuristico, Reserva
from auxiliares.validaciones import validar_numero_positivo
from negocio.entidades import UsuarioSistema


class GestorReservas:
    @staticmethod
    def crear_reserva(usuario_entidad: UsuarioSistema, paquete_id: int, cantidad_personas) -> Reserva:
        cantidad = validar_numero_positivo(cantidad_personas, "cantidad de personas", entero=True)
        conectar_bd()
        try:
            paquete = PaqueteTuristico.get_or_none(PaqueteTuristico.id == paquete_id)
            if not paquete:
                raise ValueError("El paquete turístico seleccionado no existe.")
            if paquete.cupos_disponibles < cantidad:
                raise ValueError(f"Cupos insuficientes. Disponibles: {paquete.cupos_disponibles}.")

            total_pagado = usuario_entidad.calcular_total_reserva(paquete.precio_total, cantidad)

            with db.atomic():
                reserva = Reserva.create(
                    usuario=usuario_entidad.id,
                    paquete=paquete.id,
                    cantidad_personas=cantidad,
                    total_pagado=total_pagado,
                    estado="Confirmada",
                )
                paquete.cupos_disponibles -= cantidad
                paquete.save()
            return reserva
        finally:
            cerrar_bd()

    @staticmethod
    def listar_reservas_usuario(usuario_id: int) -> list:
        conectar_bd()
        try:
            consulta = (
                Reserva.select(Reserva, PaqueteTuristico, Destino)
                .join(PaqueteTuristico)
                .join(Destino)
                .where(Reserva.usuario == usuario_id)
                .order_by(Reserva.id.desc())
            )
            return list(consulta)
        finally:
            cerrar_bd()

    @staticmethod
    def listar_todas_reservas() -> list:
        conectar_bd()
        try:
            consulta = (
                Reserva.select(Reserva, Usuario, PaqueteTuristico, Destino)
                .join(Usuario)
                .switch(Reserva)
                .join(PaqueteTuristico)
                .join(Destino)
                .order_by(Reserva.id.desc())
            )
            return list(consulta)
        finally:
            cerrar_bd()

    @staticmethod
    def cancelar_reserva(reserva_id: int, usuario_id: int = None, es_admin: bool = False):
        conectar_bd()
        try:
            reserva = Reserva.get_or_none(Reserva.id == reserva_id)
            if not reserva:
                raise ValueError("No se encontró la reserva indicada.")
            if not es_admin and reserva.usuario_id != usuario_id:
                raise ValueError("No tienes permiso para cancelar esta reserva.")
            if reserva.estado == "Cancelada":
                raise ValueError("Esta reserva ya fue cancelada anteriormente.")

            with db.atomic():
                reserva.estado = "Cancelada"
                reserva.save()
                paquete = PaqueteTuristico.get_by_id(reserva.paquete_id)
                paquete.cupos_disponibles += reserva.cantidad_personas
                paquete.save()
        finally:
            cerrar_bd()