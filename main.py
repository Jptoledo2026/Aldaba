# ALDABA - Version 0.1
# Generador de contraseñas
import secrets


def mostrar_bienvenida():
    print("==============================")
    print("           ALDABA")
    print("         Version 0.1")
    print("  Generador de contraseñas")
    print("==============================")


def solicitar_longitud():
    while True:
        try:
            longitud = int(input("Ingrese la longitud entre (4-16): "))
            if longitud >= 4 and longitud <= 16:
                return longitud
            else:
                print("La longitud debe estar entre 4 y 16 caracteres")
        except ValueError:
            print("Debe ingresar un número entero")


def solicitar_categoria(categoria):
    while True:
        respuesta = input(f"¿Desea incluir {categoria}? (S/N): ").upper()
        if respuesta == "S" or respuesta == "N":
            return respuesta
        else:
            print("Debe ingresar S para si o N para No")


def seleccionar_categorias():
    while True:
        mayusculas = solicitar_categoria("mayúsculas")
        print(f"Mayúsculas: {mayusculas}")

        minusculas = solicitar_categoria("minúsculas")
        print(f"Minúsculas: {minusculas}")

        numeros = solicitar_categoria("números")
        print(f"Números: {numeros}")

        simbolos = solicitar_categoria("símbolos")
        print(f"Símbolos: {simbolos}")

        if (
            mayusculas == "N"
            and minusculas == "N"
            and numeros == "N"
            and simbolos == "N"
        ):
            print("Necesita seleccionar al menos una categoría")
        else:
            return mayusculas, minusculas, numeros, simbolos


def construir_caracteres(mayusculas, minusculas, numeros, simbolos):
    letras_mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    letras_minusculas = "abcdefghijklmnopqrstuvwxyz"
    digitos = "0123456789"
    caracteres_especiales = "!@#$%&"

    caracteres = ""

    if mayusculas == "S":
        caracteres += letras_mayusculas

    if minusculas == "S":
        caracteres += letras_minusculas

    if numeros == "S":
        caracteres += digitos

    if simbolos == "S":
        caracteres += caracteres_especiales

    return (
        caracteres,
        letras_mayusculas,
        letras_minusculas,
        digitos,
        caracteres_especiales,
    )


def generar_contrasena(
    longitud,
    mayusculas,
    minusculas,
    numeros,
    simbolos,
    caracteres,
    letras_mayusculas,
    letras_minusculas,
    digitos,
    caracteres_especiales,
):
    contrasena = ""
    if mayusculas == "S":
        caracter = secrets.choice(letras_mayusculas)
        contrasena += caracter

    if minusculas == "S":
        caracter = secrets.choice(letras_minusculas)
        contrasena += caracter

    if numeros == "S":
        caracter = secrets.choice(digitos)
        contrasena += caracter

    if simbolos == "S":
        caracter = secrets.choice(caracteres_especiales)
        contrasena += caracter

    restantes = longitud - len(contrasena)

    for i in range(restantes):
        caracter = secrets.choice(caracteres)
        contrasena += caracter

    lista_contrasena = list(contrasena)
    secrets.SystemRandom().shuffle(lista_contrasena)
    contrasena = "".join(lista_contrasena)

    return contrasena


def mostrar_menu():
    print("\n¿Qué desea hacer?")
    print("1. Generar otra contraseña")
    print("2. Cambiar los parámetros")
    print("3. Salir del generador")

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
mostrar_bienvenida()

# Ciclo principal de configuracion
while True:
    # Solicitar la longitud de la contraseña
    longitud = solicitar_longitud()
    print(f"longitud seleccionada:{longitud}")

    # Seleccion de tipos de caracteres
    mayusculas, minusculas, numeros, simbolos = seleccionar_categorias()

    # Definicion de caracteres disponibles
    caracteres, letras_mayusculas, letras_minusculas, digitos, caracteres_especiales = (
        construir_caracteres(mayusculas, minusculas, numeros, simbolos)
    )

    while True:
        # Generacion de la contraseña
        contrasena = generar_contrasena(
            longitud,
            mayusculas,
            minusculas,
            numeros,
            simbolos,
            caracteres,
            letras_mayusculas,
            letras_minusculas,
            digitos,
            caracteres_especiales,
        )
        print(f"La contraseña generada es: {contrasena}")

        # Menu de opciones
        opcion = mostrar_menu()

        # Ejecucion de la opcion seleccionada
        if opcion == 1:
            continue
        elif opcion == 2:
            break
        elif opcion == 3:
            break
    if opcion == 3:
        break
