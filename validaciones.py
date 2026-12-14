import os
from datetime import datetime, date


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


def pausar():
    input("\nPresione Enter para continuar...")


def validar_texto(valor: str, campo: str) -> str:
    texto = valor.strip() if valor else ""
    if not texto:
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return texto


def validar_email(email: str) -> str:
    correo = validar_texto(email, "correo electrónico").lower()
    if "@" not in correo or "." not in correo.split("@")[-1]:
        raise ValueError("El formato del correo electrónico no es válido.")
    return correo


def validar_numero_positivo(valor, campo: str, entero: bool = False):
    try:
        numero = int(valor) if entero else float(valor)
    except (TypeError, ValueError):
        tipo = "entero" if entero else "numérico"
        raise ValueError(f"El campo '{campo}' debe ser un valor {tipo} válido.")
    if numero <= 0:
        raise ValueError(f"El campo '{campo}' debe ser mayor a cero.")
    return numero


def validar_fecha(fecha_texto: str) -> date:
    texto = validar_texto(fecha_texto, "fecha")
    try:
        return datetime.strptime(texto, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("La fecha debe tener el formato AAAA-MM-DD (ejemplo: 2026-12-20).")