from auxiliares.validaciones import validar_texto, validar_email, validar_numero_positivo


class UsuarioSistema:
    def __init__(self, nombre: str, email: str, rol: str, usuario_id: int = None):
        self.__id = usuario_id
        self.nombre = nombre
        self.email = email
        self.__rol = rol

    @property
    def id(self):
        return self.__id

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        self.__nombre = validar_texto(valor, "nombre")

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, valor: str):
        self.__email = validar_email(valor)

    @property
    def rol(self) -> str:
        return self.__rol

    def calcular_total_reserva(self, precio_unitario: float, cantidad_personas: int) -> float:
        raise NotImplementedError("Este método debe implementarse en las subclases.")

    def obtener_descripcion_rol(self) -> str:
        return f"Usuario general: {self.nombre}"


class Cliente(UsuarioSistema):
    def __init__(self, nombre: str, email: str, usuario_id: int = None):
        super().__init__(nombre, email, "cliente", usuario_id)

    def calcular_total_reserva(self, precio_unitario: float, cantidad_personas: int) -> float:
        subtotal = precio_unitario * cantidad_personas
        if cantidad_personas >= 4:
            return round(subtotal * 0.90, 2)
        return round(subtotal, 2)

    def obtener_descripcion_rol(self) -> str:
        return f"Cliente ({self.nombre}) - 10% dto. en grupos de 4 o más personas"


class Administrador(UsuarioSistema):
    def __init__(self, nombre: str, email: str, usuario_id: int = None):
        super().__init__(nombre, email, "admin", usuario_id)

    def calcular_total_reserva(self, precio_unitario: float, cantidad_personas: int) -> float:
        subtotal = precio_unitario * cantidad_personas
        return round(subtotal * 0.80, 2)

    def obtener_descripcion_rol(self) -> str:
        return f"Administrador ({self.nombre}) - Gestión total y 20% dto. institucional"


class DestinoNegocio:
    def __init__(self, nombre: str, pais: str, descripcion: str, actividades: str, costo_base: float, destino_id: int = None):
        self.__id = destino_id
        self.nombre = nombre
        self.pais = pais
        self.descripcion = descripcion
        self.actividades = actividades
        self.costo_base = costo_base

    @property
    def id(self):
        return self.__id

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        self.__nombre = validar_texto(valor, "nombre del destino")

    @property
    def pais(self) -> str:
        return self.__pais

    @pais.setter
    def pais(self, valor: str):
        self.__pais = validar_texto(valor, "país")

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor: str):
        self.__descripcion = validar_texto(valor, "descripción")

    @property
    def actividades(self) -> str:
        return self.__actividades

    @actividades.setter
    def actividades(self, valor: str):
        self.__actividades = validar_texto(valor, "actividades")

    @property
    def costo_base(self) -> float:
        return self.__costo_base

    @costo_base.setter
    def costo_base(self, valor: float):
        self.__costo_base = validar_numero_positivo(valor, "costo base")