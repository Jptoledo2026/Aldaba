from app import app

cliente = app.test_client()

respuesta = cliente.get("/generador")

print(respuesta.status_code)

datos = {
    "longitud": "12",
    "mayusculas": "S",
    "minusculas": "N",
    "numeros": "S",
    "simbolos": "N",
}

respuesta = cliente.post("/generador", data=datos)

print(respuesta.status_code)

contenido = respuesta.get_data(as_text=True)

assert respuesta.status_code == 200, "Error en la respuesta HTTP"

assert 'id="contrasena-generada"' in contenido, "No se generó la contraseña"

print("Prueba POST superada correctamente.")

datos["longitud"] = "3"

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

assert "La longitud debe estar entre 4 y 16 caracteres." in contenido

assert 'id="contrasena-generada"' not in contenido

print("Prueba de longitud mínima superada.")

datos["longitud"] = "17"

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

assert "La longitud debe estar entre 4 y 16 caracteres." in contenido

assert 'id="contrasena-generada"' not in contenido

print("Prueba de longitud máxima superada.")

datos["longitud"] = "abc"

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

assert "Debe ingresar un número entero." in contenido

assert 'id="contrasena-generada"' not in contenido

print("Prueba de valor no numérico superada.")

datos["longitud"] = "12"
datos["mayusculas"] = "N"
datos["minusculas"] = "N"
datos["numeros"] = "N"
datos["simbolos"] = "N"

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

assert "Debe seleccionar al menos un tipo de carácter." in contenido

assert 'id="contrasena-generada"' not in contenido

print("Prueba sin categorías superada.")

datos["mayusculas"] = "X"

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

assert "Los tipos de caracteres seleccionados no son válidos." in contenido

assert 'id="contrasena-generada"' not in contenido

print("Prueba de categoría inválida superada.")

datos = {
    "longitud": "3",
    "mayusculas": "S",
    "minusculas": "N",
    "numeros": "S",
    "simbolos": "N",
}

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

assert "La longitud debe estar entre 4 y 16 caracteres." in contenido

assert 'value="3"' in contenido

assert 'id="contrasena-generada"' not in contenido

assert contenido.count("checked") == 2

print("Prueba de conservación de parámetros superada.")

datos = {
    "longitud": "12",
    "mayusculas": "S",
    "minusculas": "N",
    "numeros": "S",
    "simbolos": "N",
}

respuesta = cliente.post("/generador", data=datos)

contenido = respuesta.get_data(as_text=True)

inicio = contenido.find('id="contrasena-generada"')

assert inicio != -1, "No se encontró el campo de contraseña"

inicio = contenido.find('value="', inicio) + len('value="')

fin = contenido.find('"', inicio)

contrasena = contenido[inicio:fin]

assert len(contrasena) == 12, "Longitud incorrecta"

assert any(c.isupper() for c in contrasena), "Faltan mayúsculas"

assert any(c.isdigit() for c in contrasena), "Faltan números"

assert all(
    c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" for c in contrasena
), "Existen caracteres no permitidos"

print("Prueba de longitud y composición superada.")

assert (
    respuesta.headers.get("Cache-Control") == "no-store"
), "No se ha configurado correctamente el control de caché"

print("Prueba de control de caché superada.")
