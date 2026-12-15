def calcular(numero1, numero2):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    return suma, resta, multiplicacion


a, b, c = calcular(10, 5)

print(a)
print(b)
print(c)
