# ALDABA - Archivo de pruebas
# Prueba de conexión a la base de datos

import base_datos

conexion = base_datos.conectar_base_datos()

print("Conexión establecida correctamente.")
print("Ruta:", base_datos.RUTA_BASE_DATOS)

conexion.close()
