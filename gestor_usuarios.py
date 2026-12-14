from peewee import IntegrityError
from datos.conexion import conectar_bd, cerrar_bd
from datos.modelos import Usuario
from auxiliares.seguridad import encriptar_password, verificar_password
from negocio.entidades import Cliente, Administrador, UsuarioSistema


class GestorUsuarios:
    @staticmethod
    def _construir_entidad(registro: Usuario) -> UsuarioSistema:
        if registro.rol == "admin":
            return Administrador(registro.nombre, registro.email, registro.id)
        return Cliente(registro.nombre, registro.email, registro.id)

    @staticmethod
    def registrar_usuario(nombre: str, email: str, password: str, rol: str = "cliente") -> UsuarioSistema:
        entidad = Administrador(nombre, email) if rol == "admin" else Cliente(nombre, email)
        password_hash = encriptar_password(password)
        conectar_bd()
        try:
            registro = Usuario.create(
                nombre=entidad.nombre,
                email=entidad.email,
                password_hash=password_hash,
                rol=entidad.rol,
            )
            return GestorUsuarios._construir_entidad(registro)
        except IntegrityError:
            raise ValueError("Ya existe un usuario registrado con ese correo electrónico.")
        finally:
            cerrar_bd()

    @staticmethod
    def autenticar_usuario(email: str, password: str) -> UsuarioSistema:
        correo = email.strip().lower() if email else ""
        conectar_bd()
        try:
            registro = Usuario.get_or_none(Usuario.email == correo)
            if not registro or not verificar_password(password, registro.password_hash):
                raise ValueError("Correo electrónico o contraseña incorrectos.")
            return GestorUsuarios._construir_entidad(registro)
        finally:
            cerrar_bd()

    @staticmethod
    def asegurar_admin_por_defecto():
        conectar_bd()
        try:
            existe_admin = Usuario.select().where(Usuario.rol == "admin").exists()
        finally:
            cerrar_bd()

        if not existe_admin:
            GestorUsuarios.registrar_usuario(
                "Administrador Principal",
                "admin@viajesaventura.cl",
                "admin1234",
                "admin",
            )