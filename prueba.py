import base_datos

base_datos.actualizar_titular(1, "Carlos")

credencial = base_datos.consultar_credencial(1)

print(credencial)