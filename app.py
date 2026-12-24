# ALDABA - Versión 0.4
# Aplicación web

from flask import Flask, render_template, request, make_response
from generador import construir_caracteres, generar_contrasena

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/generador", methods=["GET", "POST"])
def generador():

    if request.method == "POST":

        longitud = request.form.get("longitud", "")
        mayusculas = request.form.get("mayusculas", "N")
        minusculas = request.form.get("minusculas", "N")
        numeros = request.form.get("numeros", "N")
        simbolos = request.form.get("simbolos", "N")

        parametros = {
            "longitud": longitud,
            "mayusculas": mayusculas,
            "minusculas": minusculas,
            "numeros": numeros,
            "simbolos": simbolos,
        }

        try:
            longitud = int(longitud)

        except ValueError:
            return render_template(
                "generador.html", error="Debe ingresar un número entero.", **parametros
            )

        if longitud < 4 or longitud > 16:
            return render_template(
                "generador.html",
                error="La longitud debe estar entre 4 y 16 caracteres.",
                **parametros
            )

        valores_permitidos = ("S", "N")

        if (
            mayusculas not in valores_permitidos
            or minusculas not in valores_permitidos
            or numeros not in valores_permitidos
            or simbolos not in valores_permitidos
        ):
            return render_template(
                "generador.html",
                error="Los tipos de caracteres seleccionados no son válidos.",
                **parametros
            )

        if (
            mayusculas == "N"
            and minusculas == "N"
            and numeros == "N"
            and simbolos == "N"
        ):
            return render_template(
                "generador.html",
                error="Debe seleccionar al menos un tipo de carácter.",
                **parametros
            )

        (
            caracteres,
            letras_mayusculas,
            letras_minusculas,
            digitos,
            caracteres_especiales,
        ) = construir_caracteres(
            mayusculas,
            minusculas,
            numeros,
            simbolos,
        )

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

        respuesta = make_response(
            render_template("generador.html", contrasena=contrasena, **parametros)
        )

        respuesta.headers["Cache-Control"] = "no-store"

        return respuesta

    return render_template("generador.html")


@app.route("/credenciales")
def credenciales():
    return render_template("credenciales.html")


if __name__ == "__main__":
    print("Iniciando Aldaba")
    app.run()
