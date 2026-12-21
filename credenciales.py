import base_datos


def mostrar_menu_credenciales():
    print("\nGESTIÓN DE CREDENCIALES")
    print("1. Crear credencial")
    print("2. Consultar credenciales")
    print("3. Volver al menú principal")

    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion == 1 or opcion == 2 or opcion == 3:
                return opcion
            else:
                print("La opción seleccionada no es correcta")

        except ValueError:
            print("Debe ingresar la opción correcta")


def solicitar_campo_obligatorio(campo):
    while True:
        valor = input(f"Ingrese el nombre de {campo}: ").strip()
        if valor != "":
            return valor
        else:
            print(
                f"El nombre de {campo} no puede estar vacío, por favor, ingrese un nombre válido."
            )


def solicitar_contrasena():
    while True:
        contrasena = input("Ingrese la contraseña: ")
        if contrasena.strip() == "":
            print("La contraseña no puede estar vacía.")
            continue

        if contrasena == contrasena.strip():
            return contrasena
        else:
            print("La contraseña contiene espacios al inicio o al final.")

            while True:
                confirmacion = input(
                    f"¿Desea conservasr estos espacios? (S/N): "
                ).upper()
                if confirmacion == "S":
                    return contrasena
                elif confirmacion == "N":
                    print(
                        "Por favor, ingrese la contraseña nuevamente sin espacios al inicio o al final."
                    )
                    break
                else:
                    print("Debe ingresar S o N.")


def crear_credencial():
    print("\nCREAR CREDENCIAL")
    titular = solicitar_campo_obligatorio("titular")
    institucion = solicitar_campo_obligatorio("institución")
    usuario = input("Ingrese el usuario (opcional): ").strip()
    contrasena = solicitar_contrasena()
    categoria = input("Ingrese la categoría (opcional): ").strip()
    sitio_web = input("Ingrese el sitio web (opcional): ").strip()
    observaciones = input("Ingrese observaciones (opcional): ").strip()

    base_datos.insertar_credencial(
        titular, institucion, usuario, contrasena, categoria, sitio_web, observaciones
    )

    print("Credencial registrada correctamente.")


def editar_credencial(credencial):
    id_credencial = credencial[0]

    print("\nEDITAR CREDENCIAL")
    print("==============================")
    print("1. Modificar titular")
    print("2. Modificar institución")
    print("3. Modificar usuario")
    print("4. Modificar contraseña")
    print("5. Modificar categoría")
    print("6. Modificar sitio web")
    print("7. Modificar observaciones")
    print("8. Volver al detalle")

    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion == 1:
                titular = solicitar_campo_obligatorio("titular")
                base_datos.actualizar_credencial(id_credencial, "titular", titular)
                print("Titular actualizado correctamente.")

            elif opcion == 2:
                institucion = solicitar_campo_obligatorio("institución")
                base_datos.actualizar_credencial(
                    id_credencial, "institucion", institucion
                )
                print("Institución actualizada correctamente.")

            elif opcion == 3:
                usuario = input("Ingrese el nuevo usuario (opcional): ").strip()
                base_datos.actualizar_credencial(id_credencial, "usuario", usuario)
                print("Usuario actualizado correctamente.")

            elif opcion == 4:
                contrasena = solicitar_contrasena()
                base_datos.actualizar_credencial(
                    id_credencial, "contrasena", contrasena
                )
                print("Contraseña actualizada correctamente.")

            elif opcion == 5:
                categoria = input("Ingrese la nueva categoría (opcional): ").strip()
                base_datos.actualizar_credencial(id_credencial, "categoria", categoria)
                print("Categoría actualizada correctamente.")

            elif opcion == 6:
                sitio_web = input("Ingrese el nuevo sitio web (opcional): ").strip()
                base_datos.actualizar_credencial(id_credencial, "sitio_web", sitio_web)
                print("Sitio web actualizado correctamente.")

            elif opcion == 7:
                observaciones = input(
                    "Ingrese las nuevas observaciones (opcional): "
                ).strip()
                base_datos.actualizar_credencial(
                    id_credencial, "observaciones", observaciones
                )
                print("Observaciones actualizadas correctamente.")

            elif opcion == 8:
                return
            else:
                print("La opción seleccionada no es correcta")
        except ValueError:
            print("Debe ingresar un número entero")


def eliminar_credencial(credencial):
    id_credencial = credencial[0]
    print("\nELIMINAR CREDENCIAL")
    print("==============================")
    print(f"Titular: {credencial[1]}")
    print(f"Institución: {credencial[2]}")

    while True:
        confirmacion = (
            input("¿Está seguro de eliminar esta credencial? (S/N): ").strip().upper()
        )

        if confirmacion == "S":
            base_datos.eliminar_credencial(id_credencial)
            print("Credencial eliminada correctamente.")
            return True
        elif confirmacion == "N":
            return False
        else:
            print("Debe ingresar S o N.")


def mostrar_detalle_credencial(credencial):
    while True:
        print("\nDETALLE DE LA CREDENCIAL")
        print("==============================")
        print(f"ID: {credencial[0]}")
        print(f"Titular: {credencial[1]}")
        print(f"Institución: {credencial[2]}")
        print(f"Usuario: {credencial[3]}")
        print("Contraseña: ********")
        print(f"Categoría: {credencial[5]}")
        print(f"Sitio web: {credencial[6]}")
        print(f"Observaciones: {credencial[7]}")
        print("==============================")
        print("1. Mostrar contraseña")
        print("2. Editar credencial")
        print("3. Eliminar credencial")
        print("4. Volver al listado")

        try:
            opcion = int(input("Ingrese una opción: "))

            if opcion == 1:
                print(f"Contraseña: {credencial[4]}")
                input("Presione Enter para continuar...")

            elif opcion == 2:
                editar_credencial(credencial)
                credencial = base_datos.consultar_credencial(credencial[0])

            elif opcion == 3:
                if eliminar_credencial(credencial):
                    return

            elif opcion == 4:
                return

            else:
                print("La opción seleccionada no es correcta")

        except ValueError:
            print("Debe ingresar la opción correcta")


def consultar_credenciales():
    while True:
        print("\nCREDENCIALES REGISTRADAS")

        lista_credenciales = base_datos.consultar_credenciales()

        if len(lista_credenciales) == 0:
            print("No existen credenciales registradas")
            return

        for credencial in lista_credenciales:
            print(f"\nID: {credencial[0]}")
            print(f"Titular: {credencial[1]}")
            print(f"Institución: {credencial[2]}")
            print(f"Usuario: {credencial[3]}")

        print("\nIngrese el ID de la credencial que desea consultar.")
        print("Ingrese 0 para regresar al menú anterior.")

        while True:
            try:
                id_seleccionado = int(input("Seleccione un ID: "))

                if id_seleccionado == 0:
                    return

                credencial = base_datos.consultar_credencial(id_seleccionado)

                if credencial is not None:
                    mostrar_detalle_credencial(credencial)
                    break
                else:
                    print("No existe una credencial con el ID ingresado.")

            except ValueError:
                print("Debe ingresar un número entero")


def ejecutar_credenciales():
    while True:
        opcion = mostrar_menu_credenciales()
        if opcion == 1:
            crear_credencial()
        elif opcion == 2:
            consultar_credenciales()
        elif opcion == 3:
            return
