from datos.modelos import inicializar_tablas
from negocio.gestor_usuarios import GestorUsuarios
from negocio.gestor_destinos import GestorDestinos
from presentacion.menus import menu_principal


def iniciar_sistema():
    inicializar_tablas()
    GestorUsuarios.asegurar_admin_por_defecto()
    GestorDestinos.asegurar_datos_iniciales()
    menu_principal()


if __name__ == "__main__":
    try:
        iniciar_sistema()
    except Exception as error:
        print(f"Error crítico al iniciar el sistema: {error}")