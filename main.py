# ALDABA - Version 0.3
# Generador de contraseñas y gestor de credenciales con SQLite

import generador
import credenciales
import base_datos


def mostrar_bienvenida():
    print("==============================")
    print("           ALDABA")
    print("         Version 0.3")
    print("Generador y gestor de credenciales")
    print("=======================================")


def mostrar_menu_principal():
    print("\nMENÚ PRINCIPAL")
    print("1. Generador de contraseñas")
    print("2. Gestión de credenciales")
    print("3. Salir del sistema")

    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion == 1 or opcion == 2 or opcion == 3:
                return opcion
            else:
                print("La opción seleccionada no es correcta")

        except ValueError:
            print("Debe ingresar la opción correcta")


# Programa principal
base_datos.crear_tabla_credenciales()

mostrar_bienvenida()

while True:
    opcion = mostrar_menu_principal()

    if opcion == 1:
        generador.ejecutar_generador()

    elif opcion == 2:
        credenciales.ejecutar_credenciales()

    elif opcion == 3:
        print("Gracias por utilizar Aldaba")
        break
