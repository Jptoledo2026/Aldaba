import tempfile
import sqlite3
from pathlib import Path
from unittest.mock import patch

import base_datos
from app import app, obtener_categorias


def ejecutar_pruebas():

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

    # PRUEBAS DEL CATÁLOGO DE CATEGORÍAS

    print("\nPruebas del catálogo de categorías")

    categorias = obtener_categorias()

    categorias_esperadas = [
        "Bancos",
        "Compras",
        "Correo electrónico",
        "Educación",
        "Entretenimiento",
        "Instituciones públicas",
        "Redes sociales",
        "Salud",
        "Tecnología",
        "Trabajo",
    ]

    # Prueba de cantidad de categorías

    assert len(categorias) == 10

    print("Prueba de cantidad de categorías superada.")

    # Prueba de contenido del catálogo

    assert set(categorias) == set(categorias_esperadas)

    print("Prueba de contenido del catálogo superada.")

    # Prueba de orden alfabético

    assert categorias == sorted(categorias)

    print("Prueba de orden alfabético superada.")

    # Prueba de ausencia de duplicados

    assert len(categorias) == len(set(categorias))

    print("Prueba de ausencia de duplicados superada.")
   
   
   
   
   
   
   
    # PRUEBAS DEL FORMULARIO DE NUEVA CREDENCIAL

    print("\nPruebas del formulario de nueva credencial")

    respuesta = cliente.get("/credenciales/nueva")
    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert "Nueva credencial" in contenido
    assert 'name="titular"' in contenido
    assert 'name="institucion"' in contenido
    assert 'name="categoria"' in contenido
    assert 'name="usuario"' in contenido
    assert 'name="contrasena"' in contenido
    assert 'name="sitio_web"' in contenido
    assert 'name="observaciones"' in contenido

    print("Prueba de acceso al formulario superada.")

    # Prueba del selector de categorías

    inicio = contenido.index('<select id="categoria"')

    fin = contenido.index("</select>", inicio)

    selector = contenido[inicio:fin + len("</select>")]

    assert selector.count("<option ") == 11

    assert '<option value="">Sin categoría</option>' in selector

    for categoria in categorias_esperadas:

        assert f'<option value="{categoria}"' in selector

    assert "selected" not in selector

    print("Prueba del selector de categorías superada.")


    # Prueba de envío del formulario completo

    datos_credencial = {
        "titular": "Juan Perez",
        "institucion": "Netflix",
        "categoria": "Entretenimiento",
        "usuario": "usuario_prueba",
        "contrasena": "Demo1234!",
        "sitio_web": "Netflix",
        "observaciones": "Cuenta personal",
    }

    respuesta = cliente.post("/credenciales/nueva", data=datos_credencial)

    assert respuesta.status_code == 303

    destino = respuesta.headers.get("Location")

    assert destino == "/credenciales"

    respuesta = cliente.get(destino)

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert "Credencial almacenada correctamente." in contenido

    assert 'class="notificacion notificacion-success"' in contenido

    assert contenido.count("Credencial almacenada correctamente.") == 1

    print("Prueba de formulario completo superada.")
    print("Prueba de categoría de notificación superada.")

    # Prueba de consumo del mensaje flash

    respuesta = cliente.get("/credenciales")

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200

    assert "Credencial almacenada correctamente." not in contenido

    assert 'class="notificacion notificacion-success"' not in contenido

    print("Prueba de consumo del mensaje flash superada.")

    # Prueba de actualización sin duplicación de registros

    cantidad_inicial = len(base_datos.consultar_credenciales())

    assert cantidad_inicial == 1

    for intento in range(3):

        respuesta = cliente.get("/credenciales")

        assert respuesta.status_code == 200

        cantidad_actual = len(base_datos.consultar_credenciales())

        assert cantidad_actual == cantidad_inicial

    print("Prueba de actualización sin duplicación superada.")

    # Prueba de envío de campos obligatorios

    datos_minimos = {
        "titular": "Juan Perez",
        "institucion": "Netflix",
        "contrasena": "Demo1234!",
    }

    respuesta = cliente.post("/credenciales/nueva", data=datos_minimos)

    assert respuesta.status_code == 303

    destino = respuesta.headers.get("Location")

    assert destino == "/credenciales"

    respuesta = cliente.get(destino)

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert "Credencial almacenada correctamente." in contenido

    print("Prueba de campos obligatorios superada.")

    # Pruebas de validación de campos obligatorios

    campos_obligatorios = {
        "titular": "Debe ingresar el titular.",
        "institucion": "Debe ingresar la institución.",
        "contrasena": "Debe ingresar la contraseña.",
    }

    for campo, mensaje in campos_obligatorios.items():

        datos_invalidos = datos_credencial.copy()
        datos_invalidos[campo] = ""

        respuesta = cliente.post("/credenciales/nueva", data=datos_invalidos)

        contenido = respuesta.get_data(as_text=True)

        assert respuesta.status_code == 200
        assert mensaje in contenido
        assert "Credencial almacenada correctamente." not in contenido

        print(f"Prueba de {campo} obligatorio superada.")

    # Pruebas de rechazo de categorías inválidas

    categorias_invalidas = [
        "Automóviles",
        "12345",
        "bancos",
    ]

    for categoria_invalida in categorias_invalidas:

        datos_invalidos = datos_credencial.copy()

        datos_invalidos["categoria"] = categoria_invalida

        with patch("app.insertar_credencial") as almacenamiento:

            respuesta = cliente.post(
                "/credenciales/nueva",
                data=datos_invalidos
            )

            contenido = respuesta.get_data(as_text=True)

            assert respuesta.status_code == 200

            assert "Debe seleccionar una categoría válida." in contenido

            assert almacenamiento.call_count == 0

            assert "Credencial almacenada correctamente." not in contenido

            assert datos_invalidos["contrasena"] not in contenido

        print(f"Prueba de categoría inválida ({categoria_invalida}) superada.")

    # Pruebas de aceptación de categorías válidas

    casos_categorias = [
        ("Bancos", "Bancos"),
        ("Tecnología", "Tecnología"),
        (" Bancos ", "Bancos"),
        ("", ""),
    ]

    for categoria_enviada, categoria_esperada in casos_categorias:

        datos_validos = datos_credencial.copy()

        datos_validos["categoria"] = categoria_enviada

        with patch("app.insertar_credencial") as almacenamiento:

            respuesta = cliente.post(
                "/credenciales/nueva",
                data=datos_validos
            )

            assert respuesta.status_code == 303

            assert almacenamiento.call_count == 1

            assert (
                almacenamiento.call_args.kwargs["categoria"]
                == categoria_esperada
            )

            assert respuesta.headers.get("Location") == "/credenciales"

        respuesta = cliente.get("/credenciales")

        assert respuesta.status_code == 200

        print(f"Prueba de categoría válida ({categoria_enviada!r}) superada.")

    # Prueba de conservación y normalización de datos

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["titular"] = "   "
    datos_invalidos["institucion"] = "   Netflix   "
    datos_invalidos["categoria"] = "   Entretenimiento   "
    datos_invalidos["usuario"] = "   usuario_prueba   "
    datos_invalidos["sitio_web"] = "   Netflix   "
    datos_invalidos["observaciones"] = "   Cuenta personal   "

    respuesta = cliente.post("/credenciales/nueva", data=datos_invalidos)

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert "Debe ingresar el titular." in contenido

    assert 'name="titular" value=""' in contenido
    assert 'name="institucion" value="Netflix"' in contenido
    inicio = contenido.index('<option value="Entretenimiento"')
    fin = contenido.index(">", inicio)
    opcion = contenido[inicio:fin + 1]

    assert "selected" in opcion
    assert 'name="usuario" value="usuario_prueba"' in contenido
    assert 'name="sitio_web" value="Netflix"' in contenido
    assert ">Cuenta personal</textarea>" in contenido

    print("Prueba de conservación y normalización superada.")

        # Prueba de conservación de categoría ante ausencia de titular

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["titular"] = ""
    datos_invalidos["institucion"] = "Banco Pichincha"
    datos_invalidos["categoria"] = "Bancos"

    with patch("app.insertar_credencial") as almacenamiento:

        respuesta = cliente.post(
            "/credenciales/nueva",
            data=datos_invalidos
        )

        contenido = respuesta.get_data(as_text=True)

        assert respuesta.status_code == 200

        assert "Debe ingresar el titular." in contenido

        inicio = contenido.index('<option value="Bancos"')

        fin = contenido.index(">", inicio)

        opcion = contenido[inicio:fin + 1]

        assert "selected" in opcion

        assert almacenamiento.call_count == 0

        assert datos_invalidos["contrasena"] not in contenido

    print("Prueba de conservación de categoría ante ausencia de titular superada.")

        # Prueba de conservación de categoría ante ausencia de institución

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["institucion"] = ""
    datos_invalidos["categoria"] = "Tecnología"

    with patch("app.insertar_credencial") as almacenamiento:

        respuesta = cliente.post(
            "/credenciales/nueva",
            data=datos_invalidos
        )

        contenido = respuesta.get_data(as_text=True)

        assert respuesta.status_code == 200

        assert "Debe ingresar la institución." in contenido

        inicio = contenido.index('<option value="Tecnología"')

        fin = contenido.index(">", inicio)

        opcion = contenido[inicio:fin + 1]

        assert "selected" in opcion

        assert almacenamiento.call_count == 0

        assert datos_invalidos["contrasena"] not in contenido

    print("Prueba de conservación de categoría ante ausencia de institución superada.")

        # Prueba de conservación de categoría ante ausencia de contraseña

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["contrasena"] = ""
    datos_invalidos["categoria"] = "Compras"

    with patch("app.insertar_credencial") as almacenamiento:

        respuesta = cliente.post(
            "/credenciales/nueva",
            data=datos_invalidos
        )

        contenido = respuesta.get_data(as_text=True)

        assert respuesta.status_code == 200

        assert "Debe ingresar la contraseña." in contenido

        inicio = contenido.index('<option value="Compras"')

        fin = contenido.index(">", inicio)

        opcion = contenido[inicio:fin + 1]

        assert "selected" in opcion

        assert almacenamiento.call_count == 0

        inicio = contenido.index('id="contrasena"')

        fin = contenido.index(">", inicio)

        campo_contrasena = contenido[inicio:fin + 1]

        assert 'value=' not in campo_contrasena

    print("Prueba de conservación de categoría ante ausencia de contraseña superada.")

        # Prueba de conservación de categoría ante error interno de SQLite

    datos_validos = datos_credencial.copy()

    datos_validos["institucion"] = "Gmail"
    datos_validos["categoria"] = "Correo electrónico"

    with patch(
        "app.insertar_credencial",
        side_effect=sqlite3.OperationalError("Error simulado de SQLite")
    ) as almacenamiento:

        respuesta = cliente.post(
            "/credenciales/nueva",
            data=datos_validos
        )

        contenido = respuesta.get_data(as_text=True)

        assert respuesta.status_code == 500

        assert "No se pudo guardar la credencial" in contenido

        inicio = contenido.index('<option value="Correo electrónico"')

        fin = contenido.index(">", inicio)

        opcion = contenido[inicio:fin + 1]

        assert "selected" in opcion

        assert almacenamiento.call_count == 1

        assert datos_validos["contrasena"] not in contenido

        assert "Error simulado de SQLite" not in contenido

        assert "Credencial almacenada correctamente." not in contenido

    print("Prueba de conservación de categoría ante error interno de SQLite superada.")

        # Prueba de restablecimiento ante una categoría inválida

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["categoria"] = "Automóviles"

    with patch("app.insertar_credencial") as almacenamiento:

        respuesta = cliente.post(
            "/credenciales/nueva",
            data=datos_invalidos
        )

        contenido = respuesta.get_data(as_text=True)

        assert respuesta.status_code == 200

        assert "Debe seleccionar una categoría válida." in contenido

        inicio = contenido.index('<select id="categoria"')

        fin = contenido.index("</select>", inicio)

        selector = contenido[inicio:fin + len("</select>")]

        assert selector.count("<option ") == 11

        assert '<option value="">Sin categoría</option>' in selector

        assert "Automóviles" not in selector

        assert "selected" not in selector

        assert almacenamiento.call_count == 0

        assert datos_invalidos["contrasena"] not in contenido

        assert "Credencial almacenada correctamente." not in contenido

    print("Prueba de restablecimiento ante categoría inválida superada.")

    # Prueba de protección de la contraseña ante errores

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["titular"] = ""
    datos_invalidos["contrasena"] = "ClavePrueba987!"

    respuesta = cliente.post("/credenciales/nueva", data=datos_invalidos)

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert "Debe ingresar el titular." in contenido
    assert "ClavePrueba987!" not in contenido
    assert 'type="password"' in contenido

    print("Prueba de protección de contraseña superada.")

    # Pruebas de campos con espacios y campos omitidos

    for campo, mensaje in campos_obligatorios.items():

        for caso in ("espacios", "omitido"):

            datos_invalidos = datos_credencial.copy()

            if caso == "espacios":
                datos_invalidos[campo] = "   "
            else:
                del datos_invalidos[campo]

            respuesta = cliente.post("/credenciales/nueva", data=datos_invalidos)

            contenido = respuesta.get_data(as_text=True)

            assert respuesta.status_code == 200
            assert mensaje in contenido
            assert "Credencial almacenada correctamente." not in contenido

            print(f"Prueba de {campo} ({caso}) superada.")

    # PRUEBAS DE ALMACENAMIENTO EN SQLITE

    print("\nPruebas de almacenamiento en SQLite")

    registros = base_datos.consultar_credenciales()

    assert len(registros) == 2

    print("Prueba de cantidad de registros superada.")

    # Comprobar el registro completo

    registro_completo = base_datos.consultar_credencial(1)

    assert registro_completo == (
        1,
        "Juan Perez",
        "Netflix",
        "usuario_prueba",
        "Demo1234!",
        "Entretenimiento",
        "Netflix",
        "Cuenta personal",
    )

    print("Prueba de almacenamiento completo superada.")

    # Comprobar el registro con campos obligatorios

    registro_minimo = base_datos.consultar_credencial(2)

    assert registro_minimo == (2, "Juan Perez", "Netflix", "", "Demo1234!", "", "", "")

    print("Prueba de almacenamiento mínimo superada.")

    # Prueba de rechazo de registros inválidos

    cantidad_inicial = len(base_datos.consultar_credenciales())

    datos_invalidos = datos_credencial.copy()

    datos_invalidos["contrasena"] = ""

    respuesta = cliente.post("/credenciales/nueva", data=datos_invalidos)

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200

    assert "Debe ingresar la contraseña." in contenido

    cantidad_final = len(base_datos.consultar_credenciales())

    assert cantidad_inicial == cantidad_final

    print("Prueba de rechazo de almacenamiento inválido superada.")

    # Verificar ausencia de flash ante errores de validación

    respuesta = cliente.get("/credenciales")

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200

    assert "Credencial almacenada correctamente." not in contenido

    assert 'class="notificacion notificacion-success"' not in contenido

    print("Prueba de ausencia de flash ante validación superada.")

    # Prueba de error interno de almacenamiento

    cantidad_inicial = len(base_datos.consultar_credenciales())

    with patch(
        "app.insertar_credencial",
        side_effect=sqlite3.OperationalError("Error simulado de almacenamiento"),
    ):
        respuesta = cliente.post("/credenciales/nueva", data=datos_credencial)

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 500

    assert "No se pudo guardar la credencial" in contenido

    assert "Credencial almacenada correctamente." not in contenido

    assert "Demo1234!" not in contenido

    cantidad_final = len(base_datos.consultar_credenciales())

    assert cantidad_inicial == cantidad_final

    print("Prueba de error interno de almacenamiento superada.")

    # Verificar ausencia de flash ante errores internos

    respuesta = cliente.get("/credenciales")

    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200

    assert "Credencial almacenada correctamente." not in contenido

    assert 'class="notificacion notificacion-success"' not in contenido

    print("Prueba de ausencia de flash ante error interno superada.")

    print("\nPruebas de la API del generador")

    # Prueba de generación con todas las categorías
    parametros_api = {
        "longitud": 12,
        "mayusculas": "S",
        "minusculas": "S",
        "numeros": "S",
        "simbolos": "S",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 200
    assert datos_api["exito"] is True

    contrasena = datos_api["contrasena"]

    assert len(contrasena) == 12
    assert any(c.isupper() for c in contrasena)
    assert any(c.islower() for c in contrasena)
    assert any(c.isdigit() for c in contrasena)
    assert any(c in "!@#$%&" for c in contrasena)

    print("Prueba API con todas las categorías superada.")

    # Prueba de generación exclusivamente numérica
    parametros_api = {
        "longitud": 8,
        "mayusculas": "N",
        "minusculas": "N",
        "numeros": "S",
        "simbolos": "N",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 200
    assert datos_api["exito"] is True

    contrasena = datos_api["contrasena"]

    assert len(contrasena) == 8
    assert all(c in "0123456789" for c in contrasena)

    print("Prueba API exclusivamente numérica superada.")

    # Prueba de longitud mínima permitida
    parametros_api = {
        "longitud": 4,
        "mayusculas": "S",
        "minusculas": "S",
        "numeros": "S",
        "simbolos": "S",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 200
    assert datos_api["exito"] is True

    contrasena = datos_api["contrasena"]

    assert len(contrasena) == 4
    assert any(c.isupper() for c in contrasena)
    assert any(c.islower() for c in contrasena)
    assert any(c.isdigit() for c in contrasena)
    assert any(c in "!@#$%&" for c in contrasena)

    print("Prueba API de longitud mínima superada.")

    # Prueba de longitud máxima permitida
    parametros_api = {
        "longitud": 16,
        "mayusculas": "S",
        "minusculas": "S",
        "numeros": "S",
        "simbolos": "S",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 200
    assert datos_api["exito"] is True

    contrasena = datos_api["contrasena"]

    assert len(contrasena) == 16
    assert any(c.isupper() for c in contrasena)
    assert any(c.islower() for c in contrasena)
    assert any(c.isdigit() for c in contrasena)
    assert any(c in "!@#$%&" for c in contrasena)

    caracteres_permitidos = (
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ" "abcdefghijklmnopqrstuvwxyz" "0123456789" "!@#$%&"
    )

    assert all(c in caracteres_permitidos for c in contrasena)

    print("Prueba API de longitud máxima superada.")

    # Pruebas de longitudes inválidas en la API
    casos_longitud = [
        (3, "La longitud debe estar entre 4 y 16 caracteres."),
        (17, "La longitud debe estar entre 4 y 16 caracteres."),
        ("12", "Debe ingresar un número entero."),
        (12.5, "Debe ingresar un número entero."),
        (True, "Debe ingresar un número entero."),
    ]

    for longitud_prueba, error_esperado in casos_longitud:

        parametros_api = {
            "longitud": longitud_prueba,
            "mayusculas": "S",
            "minusculas": "S",
            "numeros": "S",
            "simbolos": "S",
        }

        respuesta = cliente.post("/api/generador", json=parametros_api)
        datos_api = respuesta.get_json()

        assert respuesta.status_code == 400
        assert datos_api["exito"] is False
        assert datos_api["error"] == error_esperado
        assert "contrasena" not in datos_api

        print(f"Prueba API de longitud inválida ({longitud_prueba!r}) superada.")

    # Prueba de longitud omitida
    parametros_api = {
        "mayusculas": "S",
        "minusculas": "S",
        "numeros": "S",
        "simbolos": "S",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 400
    assert datos_api["exito"] is False
    assert datos_api["error"] == "Debe ingresar un número entero."
    assert "contrasena" not in datos_api

    print("Prueba API de longitud omitida superada.")

    # Prueba sin categorías seleccionadas
    parametros_api = {
        "longitud": 12,
        "mayusculas": "N",
        "minusculas": "N",
        "numeros": "N",
        "simbolos": "N",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 400
    assert datos_api["exito"] is False
    assert datos_api["error"] == "Debe seleccionar al menos un tipo de carácter."
    assert "contrasena" not in datos_api

    print("Prueba API sin categorías superada.")

    # Prueba de categoría inválida
    parametros_api["mayusculas"] = "X"
    parametros_api["numeros"] = "S"

    respuesta = cliente.post("/api/generador", json=parametros_api)
    datos_api = respuesta.get_json()

    assert respuesta.status_code == 400
    assert datos_api["exito"] is False
    assert datos_api["error"] == "Los tipos de caracteres seleccionados no son válidos."
    assert "contrasena" not in datos_api

    print("Prueba API de categoría inválida superada.")

    # Prueba de estructura JSON incorrecta
    respuesta = cliente.post("/api/generador", json=[12, "S", "N"])

    datos_api = respuesta.get_json()

    assert respuesta.status_code == 400
    assert datos_api["exito"] is False
    assert datos_api["error"] == "Los datos enviados no son válidos."
    assert "contrasena" not in datos_api

    print("Prueba API de estructura JSON incorrecta superada.")

    # Prueba de JSON malformado
    respuesta = cliente.post(
        "/api/generador", data="{", content_type="application/json"
    )

    datos_api = respuesta.get_json()

    assert respuesta.status_code == 400
    assert datos_api["exito"] is False
    assert datos_api["error"] == "Los datos enviados no son válidos."
    assert "contrasena" not in datos_api

    print("Prueba API de JSON malformado superada.")

    # Prueba de método HTTP no permitido
    respuesta = cliente.get("/api/generador")

    assert respuesta.status_code == 405

    metodos_permitidos = respuesta.headers.get("Allow", "")
    metodos_permitidos = metodos_permitidos.split(",")
    metodos_permitidos = [m.strip() for m in metodos_permitidos]

    assert "POST" in metodos_permitidos
    assert "GET" not in metodos_permitidos

    print("Prueba API de método HTTP no permitido superada.")

    # Prueba de cabeceras HTTP en respuesta exitosa
    parametros_api = {
        "longitud": 12,
        "mayusculas": "S",
        "minusculas": "S",
        "numeros": "S",
        "simbolos": "S",
    }

    respuesta = cliente.post("/api/generador", json=parametros_api)

    assert respuesta.status_code == 200
    assert respuesta.headers.get("Content-Type") == "application/json"
    assert respuesta.headers.get("Cache-Control") == "no-store"

    print("Prueba API de cabeceras en respuesta exitosa superada.")

    # Prueba de cabeceras HTTP en respuesta de error
    parametros_api["longitud"] = 3

    respuesta = cliente.post("/api/generador", json=parametros_api)

    assert respuesta.status_code == 400
    assert respuesta.headers.get("Content-Type") == "application/json"
    assert respuesta.headers.get("Cache-Control") == "no-store"

    print("Prueba API de cabeceras en respuesta de error superada.")

    print("\nTodas las pruebas web fueron superadas correctamente.")


# Restaurar la configuración original


def prueba_limpieza_ante_error():

    ruta_original = base_datos.RUTA_BASE_DATOS

    try:

        with tempfile.TemporaryDirectory() as directorio:

            ruta_directorio = Path(directorio)

            ruta_temporal = ruta_directorio / "aldaba_prueba.db"

            with patch.object(base_datos, "RUTA_BASE_DATOS", ruta_temporal):
                base_datos.crear_tabla_credenciales()

                assert ruta_temporal.exists()

                raise AssertionError("Fallo simulado")

    except AssertionError as error:

        if str(error) != "Fallo simulado":
            raise

        assert base_datos.RUTA_BASE_DATOS == ruta_original

        assert not ruta_directorio.exists()

        print("Prueba de limpieza ante error superada.")

    else:
        raise AssertionError("No se produjo el fallo esperado.")


if __name__ == "__main__":

    ruta_original = base_datos.RUTA_BASE_DATOS

    with tempfile.TemporaryDirectory() as directorio:

        ruta_directorio = Path(directorio)

        ruta_temporal = ruta_directorio / "aldaba_prueba.db"

        with patch.object(base_datos, "RUTA_BASE_DATOS", ruta_temporal):
            base_datos.crear_tabla_credenciales()

            assert ruta_temporal.exists()

            assert base_datos.RUTA_BASE_DATOS == ruta_temporal

            assert ruta_temporal != ruta_original

            print("Configuración temporal verificada correctamente.\n")

            ejecutar_pruebas()

        assert base_datos.RUTA_BASE_DATOS == ruta_original

        print("Ruta original restaurada correctamente.")

    assert not ruta_directorio.exists()

    print("Directorio temporal eliminado correctamente.")

    prueba_limpieza_ante_error()
