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

def editar_credencial(credencial):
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
                credencial["Titular"] = solicitar_campo_obligatorio("titular")
                print("Titular actualizado correctamente.")
            elif opcion == 2:
                credencial["Institución"] = solicitar_campo_obligatorio("institución")
                print("Institución actualizada correctamente.")
            elif opcion == 3:
                credencial["Usuario"] = input("Ingrese el nuevo usuario (opcional): ").strip()
                print("Usuario actualizado correctamente.")
            elif opcion == 4:
                credencial["Contraseña"] = solicitar_contrasena()
                print("Contraseña actualizada correctamente.")
            elif opcion == 5:
                credencial["Categoría"] = input("Ingrese la nueva categoría (opcional): ").strip()
                print("Categoría actualizada correctamente.")
            elif opcion == 6:
                credencial["Sitio web"] = input("Ingrese el nuevo sitio web (opcional): ").strip()
                print("Sitio web actualizado correctamente.")
            elif opcion == 7:
                credencial["Observaciones"] = input("Ingrese las nuevas observaciones (opcional): ").strip()
                print("Observaciones actualizadas correctamente.")
            elif opcion == 8:
                return
            else:
                print("La opción seleccionada no es correcta")
        except ValueError:
            print("Debe ingresar un número entero")

def eliminar_credencial(credencial):
    print("\nELIMINAR CREDENCIAL")
    print("==============================")
    print(f"Titular: {credencial['Titular']}")
    print(f"Institución: {credencial['Institución']}")

    while True:
        confirmacion=input("¿Está seguro de eliminar esta credencial? (S/N): ").strip().upper()

        if confirmacion == "S":
            lista_credenciales.remove(credencial)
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

        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion == 1:
                print(f"Contraseña: {credencial['Contraseña']}")

            elif opcion == 2:
                editar_credencial(credencial)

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
                encontrada = False
                for credencial in lista_credenciales:
                    if credencial["id"] == id_seleccionado:
                        encontrada = True
                        mostrar_detalle_credencial(credencial)
                        break
                
                if encontrada:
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
