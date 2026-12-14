from datetime import date
from peewee import IntegrityError
from datos.conexion import conectar_bd, cerrar_bd
from datos.modelos import Destino, PaqueteTuristico
from auxiliares.validaciones import validar_texto, validar_numero_positivo, validar_fecha
from negocio.entidades import DestinoNegocio


class GestorDestinos:
    @staticmethod
    def crear_destino(nombre: str, pais: str, descripcion: str, actividades: str, costo_base) -> Destino:
        entidad = DestinoNegocio(nombre, pais, descripcion, actividades, costo_base)
        conectar_bd()
        try:
            return Destino.create(
                nombre=entidad.nombre,
                pais=entidad.pais,
                descripcion=entidad.descripcion,
                actividades=entidad.actividades,
                costo_base=entidad.costo_base,
            )
        except IntegrityError:
            raise ValueError("Ya existe un destino registrado con ese nombre.")
        finally:
            cerrar_bd()

    @staticmethod
    def listar_destinos() -> list:
        conectar_bd()
        try:
            return list(Destino.select().order_by(Destino.id))
        finally:
            cerrar_bd()

    @staticmethod
    def actualizar_destino(destino_id: int, nombre: str, pais: str, descripcion: str, actividades: str, costo_base):
        entidad = DestinoNegocio(nombre, pais, descripcion, actividades, costo_base, destino_id)
        conectar_bd()
        try:
            destino = Destino.get_or_none(Destino.id == destino_id)
            if not destino:
                raise ValueError("No se encontró el destino indicado.")
            destino.nombre = entidad.nombre
            destino.pais = entidad.pais
            destino.descripcion = entidad.descripcion
            destino.actividades = entidad.actividades
            destino.costo_base = entidad.costo_base
            destino.save()
        except IntegrityError:
            raise ValueError("Ya existe otro destino con ese nombre.")
        finally:
            cerrar_bd()

    @staticmethod
    def eliminar_destino(destino_id: int):
        conectar_bd()
        try:
            destino = Destino.get_or_none(Destino.id == destino_id)
            if not destino:
                raise ValueError("No se encontró el destino indicado.")
            destino.delete_instance(recursive=True)
        finally:
            cerrar_bd()

    @staticmethod
    def crear_paquete(nombre: str, destino_id: int, fecha_inicio_txt: str, fecha_fin_txt: str, precio_total, cupos) -> PaqueteTuristico:
        nombre_valido = validar_texto(nombre, "nombre del paquete")
        fecha_inicio = validar_fecha(fecha_inicio_txt)
        fecha_fin = validar_fecha(fecha_fin_txt)
        if fecha_fin < fecha_inicio:
            raise ValueError("La fecha de término no puede ser anterior a la fecha de inicio.")
        precio_valido = validar_numero_positivo(precio_total, "precio total")
        cupos_validos = validar_numero_positivo(cupos, "cupos disponibles", entero=True)

        conectar_bd()
        try:
            destino = Destino.get_or_none(Destino.id == destino_id)
            if not destino:
                raise ValueError("El ID de destino ingresado no existe.")
            return PaqueteTuristico.create(
                nombre=nombre_valido,
                destino=destino,
                fecha_inicio=fecha_inicio,
                fecha_fin=fecha_fin,
                precio_total=precio_valido,
                cupos_disponibles=cupos_validos,
            )
        finally:
            cerrar_bd()

    @staticmethod
    def listar_paquetes() -> list:
        conectar_bd()
        try:
            consulta = (
                PaqueteTuristico.select(PaqueteTuristico, Destino)
                .join(Destino)
                .order_by(PaqueteTuristico.id)
            )
            return list(consulta)
        finally:
            cerrar_bd()

    @staticmethod
    def actualizar_paquete(paquete_id: int, nombre: str, destino_id: int, fecha_inicio_txt: str, fecha_fin_txt: str, precio_total, cupos):
        nombre_valido = validar_texto(nombre, "nombre del paquete")
        fecha_inicio = validar_fecha(fecha_inicio_txt)
        fecha_fin = validar_fecha(fecha_fin_txt)
        if fecha_fin < fecha_inicio:
            raise ValueError("La fecha de término no puede ser anterior a la fecha de inicio.")
        precio_valido = validar_numero_positivo(precio_total, "precio total")
        cupos_validos = validar_numero_positivo(cupos, "cupos disponibles", entero=True)

        conectar_bd()
        try:
            paquete = PaqueteTuristico.get_or_none(PaqueteTuristico.id == paquete_id)
            if not paquete:
                raise ValueError("No se encontró el paquete turístico indicado.")
            destino = Destino.get_or_none(Destino.id == destino_id)
            if not destino:
                raise ValueError("El ID de destino ingresado no existe.")
            paquete.nombre = nombre_valido
            paquete.destino = destino
            paquete.fecha_inicio = fecha_inicio
            paquete.fecha_fin = fecha_fin
            paquete.precio_total = precio_valido
            paquete.cupos_disponibles = cupos_validos
            paquete.save()
        finally:
            cerrar_bd()

    @staticmethod
    def eliminar_paquete(paquete_id: int):
        conectar_bd()
        try:
            paquete = PaqueteTuristico.get_or_none(PaqueteTuristico.id == paquete_id)
            if not paquete:
                raise ValueError("No se encontró el paquete turístico indicado.")
            paquete.delete_instance(recursive=True)
        finally:
            cerrar_bd()

    @staticmethod
    def asegurar_datos_iniciales():
        conectar_bd()
        try:
            hay_destinos = Destino.select().exists()
        finally:
            cerrar_bd()

        if not hay_destinos:
            d1 = GestorDestinos.crear_destino(
                "Torres del Paine",
                "Chile",
                "Parque nacional en la Patagonia chilena con glaciares y macizos graníticos.",
                "Trekking Circuito W, navegación Lago Grey, avistamiento de fauna",
                180000,
            )
            d2 = GestorDestinos.crear_destino(
                "San Pedro de Atacama",
                "Chile",
                "Oasis en el desierto más árido del mundo con salares y géiseres.",
                "Valle de la Luna, Géiseres del Tatio, Laguna Cejar",
                150000,
            )
            GestorDestinos.crear_paquete(
                "Expedición Patagonia 5D/4N",
                d1.id,
                "2026-12-20",
                "2026-12-24",
                320000,
                15,
            )
            GestorDestinos.crear_paquete(
                "Aventura Altiplánica 4D/3N",
                d2.id,
                "2026-12-26",
                "2026-12-29",
                260000,
                12,
            )