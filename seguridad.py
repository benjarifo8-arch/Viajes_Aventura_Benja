import getpass
import bcrypt
import maskpass


def encriptar_password(password: str) -> str:
    if not password or len(password.strip()) < 4:
        raise ValueError("La contraseña debe tener al menos 4 caracteres.")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verificar_password(password: str, password_hash: str) -> bool:
    if not password or not password_hash:
        return False
    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8"),
    )


def leer_password_oculta(mensaje: str = "Contraseña: ") -> str:
    try:
        return maskpass.askpass(prompt=mensaje, mask="*")
    except Exception:
        return getpass.getpass(mensaje)