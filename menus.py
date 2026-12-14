from auxiliares.seguridad import leer_password_oculta
from auxiliares.validaciones import (
    limpiar_pantalla,
    pausar,
    validar_numero_positivo,
)
from negocio.entidades import UsuarioSistema
from negocio.gestor_usuarios import GestorUsuarios
from negocio.gestor_destinos import GestorDestinos
from negocio.gestor_reservas import GestorReservas


def mostrar_tabla_destinos():
    destinos = GestorDestinos.listar_destinos()
    if not destinos:
        print("No hay destinos registrados.")
        return
    print("\n--- DESTINOS DISPONIBLES ---")
    for d in destinos:
        print(f"[{d.id}] {d.nombre} ({d.pais}) | Costo base: ${d.costo_base:,.0f}")
        print(f"    Descripción: {d.descripcion}")
        print(f"    Actividades: {d.actividades}")


def mostrar_tabla_paquetes():
    paquetes = GestorDestinos.listar_paquetes()
    if not paquetes:
        print("No hay paquetes turísticos registrados.")
        return
    print("\n--- PAQUETES TURÍSTICOS ---")
    for p in paquetes:
        print(
            f"[{p.id}] {p.nombre} -> Destino: {p.destino.nombre} | "
            f"Fechas: {p.fecha_inicio} al {p.fecha_fin} | "
            f"Precio: ${p.precio_total:,.0f} | Cupos: {p.cupos_disponibles}"
        )


def menu_administrador(admin: UsuarioSistema):
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("       PANEL ADMINISTRADOR - VIAJES AVENTURA")
        print("==================================================")
        print(admin.obtener_descripcion_rol())
        print("--------------------------------------------------")
        print("1. Listar destinos")
        print("2. Crear destino")
        print("3. Actualizar destino")
        print("4. Eliminar destino")
        print("5. Listar paquetes turísticos")
        print("6. Crear paquete turístico")
        print("7. Actualizar paquete turístico")
        print("8. Eliminar paquete turístico")
        print("9. Ver todas las reservas")
        print("10. Cancelar una reserva")
        print("0. Cerrar sesión")
        print("==================================================")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                mostrar_tabla_destinos()
                pausar()

            elif opcion == "2":
                print("\n--- NUEVO DESTINO ---")
                nombre = input("Nombre del destino: ")
                pais = input("País: ")
                descripcion = input("Descripción: ")
                actividades = input("Actividades incluidas: ")
                costo = input("Costo base ($): ")
                GestorDestinos.crear_destino(nombre, pais, descripcion, actividades, costo)
                print("Destino creado correctamente.")
                pausar()

            elif opcion == "3":
                mostrar_tabla_destinos()
                destino_id = validar_numero_positivo(input("\nID del destino a actualizar: "), "ID", entero=True)
                nombre = input("Nuevo nombre: ")
                pais = input("Nuevo país: ")
                descripcion = input("Nueva descripción: ")
                actividades = input("Nuevas actividades: ")
                costo = input("Nuevo costo base ($): ")
                GestorDestinos.actualizar_destino(destino_id, nombre, pais, descripcion, actividades, costo)
                print("Destino actualizado correctamente.")
                pausar()

            elif opcion == "4":
                mostrar_tabla_destinos()
                destino_id = validar_numero_positivo(input("\nID del destino a eliminar: "), "ID", entero=True)
                GestorDestinos.eliminar_destino(destino_id)
                print("Destino eliminado correctamente.")
                pausar()

            elif opcion == "5":
                mostrar_tabla_paquetes()
                pausar()

            elif opcion == "6":
                mostrar_tabla_destinos()
                print("\n--- NUEVO PAQUETE TURÍSTICO ---")
                nombre = input("Nombre del paquete: ")
                destino_id = validar_numero_positivo(input("ID del destino asociado: "), "ID de destino", entero=True)
                f_inicio = input("Fecha de inicio (AAAA-MM-DD): ")
                f_fin = input("Fecha de término (AAAA-MM-DD): ")
                precio = input("Precio total por persona ($): ")
                cupos = input("Cupos disponibles: ")
                GestorDestinos.crear_paquete(nombre, destino_id, f_inicio, f_fin, precio, cupos)
                print("Paquete turístico creado correctamente.")
                pausar()

            elif opcion == "7":
                mostrar_tabla_paquetes()
                paquete_id = validar_numero_positivo(input("\nID del paquete a actualizar: "), "ID", entero=True)
                mostrar_tabla_destinos()
                nombre = input("Nuevo nombre del paquete: ")
                destino_id = validar_numero_positivo(input("Nuevo ID de destino: "), "ID de destino", entero=True)
                f_inicio = input("Nueva fecha de inicio (AAAA-MM-DD): ")
                f_fin = input("Nueva fecha de término (AAAA-MM-DD): ")
                precio = input("Nuevo precio total ($): ")
                cupos = input("Nuevos cupos disponibles: ")
                GestorDestinos.actualizar_paquete(paquete_id, nombre, destino_id, f_inicio, f_fin, precio, cupos)
                print("Paquete actualizado correctamente.")
                pausar()

            elif opcion == "8":
                mostrar_tabla_paquetes()
                paquete_id = validar_numero_positivo(input("\nID del paquete a eliminar: "), "ID", entero=True)
                GestorDestinos.eliminar_paquete(paquete_id)
                print("Paquete eliminado correctamente.")
                pausar()

            elif opcion == "9":
                reservas = GestorReservas.listar_todas_reservas()
                if not reservas:
                    print("No existen reservas registradas.")
                else:
                    print("\n--- TODAS LAS RESERVAS ---")
                    for r in reservas:
                        print(
                            f"[{r.id}] Cliente: {r.usuario.nombre} ({r.usuario.email}) | "
                            f"Paquete: {r.paquete.nombre} ({r.paquete.destino.nombre}) | "
                            f"Personas: {r.cantidad_personas} | Total: ${r.total_pagado:,.0f} | "
                            f"Estado: {r.estado}"
                        )
                pausar()

            elif opcion == "10":
                reserva_id = validar_numero_positivo(input("\nID de la reserva a cancelar: "), "ID", entero=True)
                GestorReservas.cancelar_reserva(reserva_id, es_admin=True)
                print("Reserva cancelada y cupos devueltos correctamente.")
                pausar()

            elif opcion == "0":
                break

            else:
                print("Opción inválida.")
                pausar()

        except ValueError as error:
            print(f"\nError: {error}")
            pausar()
        except Exception as error:
            print(f"\nError inesperado: {error}")
            pausar()


def menu_cliente(cliente: UsuarioSistema):
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("         PORTAL CLIENTE - VIAJES AVENTURA")
        print("==================================================")
        print(cliente.obtener_descripcion_rol())
        print("--------------------------------------------------")
        print("1. Ver destinos disponibles")
        print("2. Ver paquetes turísticos disponibles")
        print("3. Realizar una reserva")
        print("4. Ver mis reservas")
        print("5. Cancelar una reserva")
        print("0. Cerrar sesión")
        print("==================================================")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                mostrar_tabla_destinos()
                pausar()

            elif opcion == "2":
                mostrar_tabla_paquetes()
                pausar()

            elif opcion == "3":
                mostrar_tabla_paquetes()
                paquete_id = validar_numero_positivo(input("\nIngrese ID del paquete a reservar: "), "ID", entero=True)
                cantidad = input("Cantidad de personas: ")
                reserva = GestorReservas.crear_reserva(cliente, paquete_id, cantidad)
                print(f"\nReserva #{reserva.id} confirmada exitosamente.")
                print(f"Total pagado (con descuento aplicado si corresponde): ${reserva.total_pagado:,.0f}")
                pausar()

            elif opcion == "4":
                reservas = GestorReservas.listar_reservas_usuario(cliente.id)
                if not reservas:
                    print("Aún no tienes reservas registradas.")
                else:
                    print("\n--- MIS RESERVAS ---")
                    for r in reservas:
                        print(
                            f"[{r.id}] Paquete: {r.paquete.nombre} ({r.paquete.destino.nombre}) | "
                            f"Personas: {r.cantidad_personas} | Total: ${r.total_pagado:,.0f} | "
                            f"Estado: {r.estado}"
                        )
                pausar()

            elif opcion == "5":
                reservas = GestorReservas.listar_reservas_usuario(cliente.id)
                if not reservas:
                    print("No tienes reservas para cancelar.")
                else:
                    for r in reservas:
                        print(f"[{r.id}] {r.paquete.nombre} - Estado: {r.estado}")
                    reserva_id = validar_numero_positivo(input("\nID de la reserva a cancelar: "), "ID", entero=True)
                    GestorReservas.cancelar_reserva(reserva_id, usuario_id=cliente.id)
                    print("Reserva cancelada correctamente.")
                pausar()

            elif opcion == "0":
                break

            else:
                print("Opción inválida.")
                pausar()

        except ValueError as error:
            print(f"\nError: {error}")
            pausar()
        except Exception as error:
            print(f"\nError inesperado: {error}")
            pausar()


def menu_principal():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("        SISTEMA DE GESTIÓN VIAJES AVENTURA")
        print("==================================================")
        print("1. Iniciar sesión")
        print("2. Registrarse como cliente")
        print("0. Salir")
        print("==================================================")
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                print("\n--- INICIAR SESIÓN ---")
                email = input("Correo electrónico: ")
                password = leer_password_oculta("Contraseña: ")
                usuario = GestorUsuarios.autenticar_usuario(email, password)
                if usuario.rol == "admin":
                    menu_administrador(usuario)
                else:
                    menu_cliente(usuario)

            elif opcion == "2":
                print("\n--- REGISTRO DE NUEVO CLIENTE ---")
                nombre = input("Nombre completo: ")
                email = input("Correo electrónico: ")
                password = leer_password_oculta("Cree una contraseña (mínimo 4 caracteres): ")
                cliente = GestorUsuarios.registrar_usuario(nombre, email, password, "cliente")
                print(f"\nCuenta creada con éxito. Bienvenido/a, {cliente.nombre}.")
                pausar()

            elif opcion == "0":
                print("Saliendo de Viajes Aventura...")
                break

            else:
                print("Opción inválida.")
                pausar()

        except ValueError as error:
            print(f"\nError: {error}")
            pausar()
        except Exception as error:
            print(f"\nError inesperado: {error}")
            pausar()