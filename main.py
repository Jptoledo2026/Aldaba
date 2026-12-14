# ALDABA - Version 0.1
# Generador de contraseñas

print("==============================")
print("           ALDABA")
print("         Version 0.1")
print("  Generador de contraseñas")
print("==============================")

import secrets
# Ciclo principal de configuracion
while True:
    # Solicitar la longitud de la contraseña
    while True:
        try: 
            longitud=int(input("Ingrese la longitud entre (4-16): "))
            if longitud >=4 and longitud <=16:
                break
            else:
                print("La longitud debe estar entre 4 y 16 caracteres")
        except ValueError:
            print("Debe ingresar un número entero")
    print(f"longitud seleccionada:{longitud}")
    # Seleccion de tipos de caracteres
    while True:
        
        while True:
                mayusculas = input("¿Desea incluir mayúsculas? (S/N): ").upper()
                if mayusculas == "S" or mayusculas == "N":
                    break
                else: 
                    print("Debe ingresar S para si o N para No")
        print(f"Mayúsculas: {mayusculas}")

        while True:
                minusculas = input("¿Desea incluir minúsculas? (S/N): ").upper()
                if minusculas == "S" or minusculas == "N":
                    break
                else: 
                    print("Debe ingresar S para si o N para No")
        print(f"Minúsculas: {minusculas}")

        while True:
                numeros = input("¿Desea incluir números? (S/N): ").upper()
                if numeros == "S" or numeros == "N":
                    break
                else: 
                    print("Debe ingresar S para si o N para No")
        print(f"Números: {numeros}")

        while True:
                simbolos = input("¿Desea incluir símbolos? (S/N): ").upper()
                if simbolos == "S" or simbolos == "N":
                    break
                else: 
                    print("Debe ingresar S para si o N para No")
        print(f"Símbolos: {simbolos}")
    # Validacion conjunta de los tipos de caracteres
        if mayusculas=="N" and minusculas=="N" and numeros=="N" and simbolos=="N":
            print("Necesita seleccionar al menos una categoria entre mayusculas, minusculas, numeros y simbolos")
        else:
            break
    # Definicion de caracteres disponibles
    letras_mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    letras_minusculas = "abcdefghijklmnopqrstuvwxyz"
    digitos = "0123456789"
    caracteres_especiales = "!@#$%&"
    # Construccion del conjunto de caracteres
    caracteres=""
    if mayusculas =="S":
        caracteres+=letras_mayusculas

    if minusculas =="S":
        caracteres+=letras_minusculas

    if numeros =="S":
        caracteres+=digitos

    if simbolos =="S":
        caracteres+=caracteres_especiales
    while True:

        # Generacion de la contraseña
        contrasena = ""
        if mayusculas=="S":
            caracter=(secrets.choice(letras_mayusculas))
            contrasena+=caracter

        if minusculas=="S":
            caracter=(secrets.choice(letras_minusculas))
            contrasena+=caracter

        if numeros=="S":
            caracter=(secrets.choice(digitos))
            contrasena+=caracter

        if simbolos=="S":
            caracter=(secrets.choice(caracteres_especiales))
            contrasena+=caracter

        restantes =longitud-len(contrasena)

        for i in range(restantes):
            caracter=(secrets.choice(caracteres))
            contrasena+=caracter
        # Mezcla aleatoria de caracteres
        lista_contrasena = list(contrasena)
        secrets.SystemRandom().shuffle(lista_contrasena)
        contrasena="".join(lista_contrasena)
        print(f"La contraseña generada es: {contrasena}")
        # Menu de opciones
        print("\n¿Qué desea hacer?")
        print("1. Generar otra contraseña")
        print("2. Cambiar los parámetros")
        print("3. Salir del generador")

        while True:
            try: 
                opcion=int(input("Ingresa una opción: "))
                if opcion ==1 or opcion ==2 or opcion ==3:
                    break
                else:
                    print("La opcion seleccionada no es correcta")
            except ValueError:
                print("Debe ingresar la opción correcta")
        # Ejecucion de la opcion seleccionada
        if opcion == 1:
            continue
        elif opcion==2:
            break
        elif opcion == 3:
            break
    if opcion==3:
        break