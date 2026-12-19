lista_credenciales = []
siguiente_id = 1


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
    global siguiente_id
    print("\nCREAR CREDENCIAL")
    titular = solicitar_campo_obligatorio("titular")
    institucion = solicitar_campo_obligatorio("institución")
    usuario = input("Ingrese el usuario (opcional): ").strip()
    contrasena = solicitar_contrasena()
    categoria = input("Ingrese la categoría (opcional): ").strip()
    sitio_web = input("Ingrese el sitio web (opcional): ").strip()
    observaciones = input("Ingrese observaciones (opcional): ").strip()

    credencial = {
        "id": siguiente_id,
        "Titular": titular,
        "Institución": institucion,
        "Usuario": usuario,
        "Contraseña": contrasena,
        "Categoría": categoria,
        "Sitio web": sitio_web,
        "Observaciones": observaciones,
    }
    lista_credenciales.append(credencial)
    siguiente_id += 1
    print("Credencial registrada correctamente.")


def mostrar_detalle_credencial(credencial):
    print("\nDETALLE DE LA CREDENCIAL")
    print("==============================")
    print(f"ID: {credencial['id']}")
    print(f"Titular: {credencial['Titular']}")
    print(f"Institución: {credencial['Institución']}")
    print(f"Usuario: {credencial['Usuario']}")
    print("Contraseña: ********")
    print(f"Categoría: {credencial['Categoría']}")
    print(f"Sitio web: {credencial['Sitio web']}")
    print(f"Observaciones: {credencial['Observaciones']}")
    print("==============================")
    print("1. Mostrar contraseña")
    print("2. Editar credencial")
    print("3. Eliminar credencial")
    print("4. Volver al listado")

    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion == 1:
                print(f"Contraseña: {credencial['Contraseña']}")

            elif opcion == 2:
                print("Editar credencial")

            elif opcion == 3:
                print("Eliminar credencial")

            elif opcion == 4:
                return

            else:
                print("La opción seleccionada no es correcta")

        except ValueError:
            print("Debe ingresar la opción correcta")


def consultar_credenciales():
    print("\nCREDENCIALES REGISTRADAS")

    if len(lista_credenciales) == 0:
        print("No existen credenciales registradas")
        return

    for credencial in lista_credenciales:
        print(f"\nID: {credencial['id']}")
        print(f"Titular: {credencial['Titular']}")
        print(f"Institución: {credencial['Institución']}")
        print(f"Usuario: {credencial['Usuario']}")

    print("\nIngrese el ID de la credencial que desea consultar.")
    print("Ingrese 0 para regresar al menú anterior.")

    while True:
        try:
            id_seleccionado = int(input("Seleccione un ID: "))

            if id_seleccionado == 0:
                return
            for credencial in lista_credenciales:
                if credencial["id"] == id_seleccionado:
                    mostrar_detalle_credencial(credencial)
                    return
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
