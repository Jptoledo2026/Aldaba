# ALDABA - Versión 0.4
# Aplicación web
import os
import sqlite3

from flask import (
    Flask,
    render_template,
    request,
    make_response,
    jsonify,
    redirect,
    url_for,
    flash,
)
from generador import construir_caracteres, generar_contrasena
from base_datos import (
    crear_tabla_credenciales,
    insertar_credencial,
    consultar_resumen_credenciales,
)

COLORES_CATEGORIAS = {
    "bancos": "bancos",
    "entretenimiento": "entretenimiento",
    "tecnología": "tecnologia",
    "compras": "compras",
    "correo electrónico": "correo",
    "instituciones públicas": "instituciones",
    "redes sociales": "redes-sociales",
    "educación": "educacion",
    "trabajo": "trabajo",
    "salud": "salud",
}

def obtener_categorias():
    categorias = COLORES_CATEGORIAS.keys()
    categorias = [categoria.capitalize() for categoria in categorias]
    categorias = sorted(categorias)
    return categorias


def obtener_color_categoria(categoria):
    categoria = (categoria or "").strip().lower()

    return COLORES_CATEGORIAS.get(categoria, "predeterminado")


app = Flask(__name__)
app.jinja_env.globals["obtener_color_categoria"] = obtener_color_categoria
app.config["SECRET_KEY"] = os.environ.get("ALDABA_SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("No se ha configurado ALDABA_SECRET_KEY.")


@app.route("/")
def inicio():
    return render_template("index.html")


def validar_parametros_generador(longitud, mayusculas, minusculas, numeros, simbolos):

    try:

        longitud = int(longitud)

    except (ValueError, TypeError):

        return None, "Debe ingresar un número entero."

    if longitud < 4 or longitud > 16:

        return None, "La longitud debe estar entre 4 y 16 caracteres."

    valores_permitidos = ("S", "N")

    if (
        mayusculas not in valores_permitidos
        or minusculas not in valores_permitidos
        or numeros not in valores_permitidos
        or simbolos not in valores_permitidos
    ):

        return None, "Los tipos de caracteres seleccionados no son válidos."

    if mayusculas == "N" and minusculas == "N" and numeros == "N" and simbolos == "N":

        return None, "Debe seleccionar al menos un tipo de carácter."

    return longitud, None


def generar_contrasena_web(longitud, mayusculas, minusculas, numeros, simbolos):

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

    return contrasena


def respuesta_api(datos, codigo_estado):

    respuesta = jsonify(datos)

    respuesta.status_code = codigo_estado

    respuesta.headers["Cache-Control"] = "no-store"

    return respuesta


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

        longitud, error = validar_parametros_generador(
            longitud, mayusculas, minusculas, numeros, simbolos
        )

        if error is not None:

            return render_template("generador.html", error=error, **parametros)

        contrasena = generar_contrasena_web(
            longitud, mayusculas, minusculas, numeros, simbolos
        )

        respuesta = make_response(
            render_template("generador.html", contrasena=contrasena, **parametros)
        )

        respuesta.headers["Cache-Control"] = "no-store"

        return respuesta

    return render_template("generador.html")


@app.route("/api/generador", methods=["POST"])
def api_generador():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):

        return respuesta_api(
            {"exito": False, "error": "Los datos enviados no son válidos."}, 400
        )

    longitud = datos.get("longitud")
    mayusculas = datos.get("mayusculas", "N")
    minusculas = datos.get("minusculas", "N")
    numeros = datos.get("numeros", "N")
    simbolos = datos.get("simbolos", "N")

    if type(longitud) is not int:

        return respuesta_api(
            {"exito": False, "error": "Debe ingresar un número entero."}, 400
        )

    longitud, error = validar_parametros_generador(
        longitud, mayusculas, minusculas, numeros, simbolos
    )

    if error is not None:

        return respuesta_api({"exito": False, "error": error}, 400)

    contrasena = generar_contrasena_web(
        longitud, mayusculas, minusculas, numeros, simbolos
    )

    return respuesta_api({"exito": True, "contrasena": contrasena}, 200)


@app.route("/credenciales")
def credenciales():

    try:
        registros = consultar_resumen_credenciales()

    except sqlite3.Error:

        flash(
            "No se pudieron recuperar las credenciales. "
            "Por favor, intente nuevamente en unos minutos.",
            "error",
        )

        return render_template("credenciales.html", credenciales=[]), 500

    return render_template("credenciales.html", credenciales=registros)


@app.route("/credenciales/nueva", methods=["GET", "POST"])
def nueva_credencial():

    categorias = obtener_categorias()

    if request.method == "POST":

        titular = request.form.get("titular", "").strip()
        institucion = request.form.get("institucion", "").strip()
        categoria = request.form.get("categoria", "").strip()
        usuario = request.form.get("usuario", "").strip()
        contrasena = request.form.get("contrasena", "")
        sitio_web = request.form.get("sitio_web", "").strip()
        observaciones = request.form.get("observaciones", "").strip()

        datos = {
            "titular": titular,
            "institucion": institucion,
            "categoria": categoria,
            "usuario": usuario,
            "sitio_web": sitio_web,
            "observaciones": observaciones,
        }

        if not titular:
            return render_template(
                "nueva_credencial.html", error="Debe ingresar el titular.", datos=datos,categorias=categorias,
            )
        

        if not institucion:
            return render_template(
                "nueva_credencial.html",
                error="Debe ingresar la institución.",
                datos=datos, categorias=categorias,
            )

        if not contrasena.strip():
            return render_template(
                "nueva_credencial.html",
                error="Debe ingresar la contraseña.",
                datos=datos, categorias=categorias,
            )
        if categoria and categoria not in categorias:
            return render_template(
                "nueva_credencial.html",
                error="Debe seleccionar una categoría válida.",
                datos=datos,
                categorias=categorias,
            )


        try:

            insertar_credencial(
                titular=titular,
                institucion=institucion,
                usuario=usuario,
                contrasena=contrasena,
                categoria=categoria,
                sitio_web=sitio_web,
                observaciones=observaciones,
            )

        except sqlite3.Error:
            return (
                render_template(
                    "nueva_credencial.html",
                    error="No se pudo guardar la credencial debido a un problema interno del sistema. Por favor, intente nuevamente en unos minutos. Si el problema persiste, contacte con soporte técnico.",
                    datos=datos, categorias=categorias,
                ),
                500,
            )
        flash("Credencial almacenada correctamente.", "success")

        return redirect(url_for("credenciales"), code=303)

    return render_template(
        "nueva_credencial.html",
        datos={},
        categorias=categorias,
    )


if __name__ == "__main__":
    print("Iniciando Aldaba")

    crear_tabla_credenciales()

    print("Base de datos inicializada correctamente.")

    app.run()
