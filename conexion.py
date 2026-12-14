import os
from dotenv import load_dotenv
from peewee import MySQLDatabase, Model

load_dotenv()

db = MySQLDatabase(
    os.getenv("DB_NAME", "viajes_aventura_db"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT") or 3306),
    charset="utf8mb4",
)


class BaseModel(Model):
    class Meta:
        database = db


def conectar_bd():
    if db.is_closed():
        db.connect()


def cerrar_bd():
    if not db.is_closed():
        db.close()


if __name__ == "__main__":
    try:
        conectar_bd()
        print(f"Conexión exitosa a: {os.getenv('DB_NAME')}")
    except Exception as error:
        print(f"Error al conectar con MySQL: {error}")
    finally:
        cerrar_bd()