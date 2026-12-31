import sqlite3
from pathlib import Path

RUTA_PROYECTO = Path(__file__).resolve().parent
RUTA_BASE_DATOS = RUTA_PROYECTO / "aldaba.db"


def conectar_base_datos():
    conexion = sqlite3.connect(RUTA_BASE_DATOS)
    return conexion


def crear_tabla_credenciales():
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS credenciales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titular TEXT NOT NULL,
            institucion TEXT NOT NULL,
            usuario TEXT,
            contrasena TEXT NOT NULL,
            categoria TEXT,
            sitio_web TEXT,
            observaciones TEXT
        )
    """)

    conexion.commit()
    conexion.close()


def insertar_credencial(
    titular, institucion, usuario, contrasena, categoria, sitio_web, observaciones
):

    conexion = conectar_base_datos()

    try:

        cursor = conexion.cursor()

        cursor.execute(
            """
            INSERT INTO credenciales (
                titular,
                institucion,
                usuario,
                contrasena,
                categoria,
                sitio_web,
                observaciones
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
            (
                titular,
                institucion,
                usuario,
                contrasena,
                categoria,
                sitio_web,
                observaciones,
            ),
        )

        conexion.commit()

    finally:

        conexion.close()


def consultar_credenciales():
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT id, titular, institucion, usuario
    FROM credenciales
""")

    credenciales = cursor.fetchall()

    conexion.close()

    return credenciales


def consultar_resumen_credenciales():

    conexion = conectar_base_datos()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, titular, institucion, categoria, usuario
            FROM credenciales
            ORDER BY id ASC
        """)

        credenciales = cursor.fetchall()

        return credenciales

    finally:
        conexion.close()


def consultar_credencial(id_credencial):
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM credenciales WHERE id = ?", (id_credencial,))

    credencial = cursor.fetchone()

    conexion.close()
    return credencial


def actualizar_credencial(id_credencial, campo, valor):
    campos_permitidos = (
        "titular",
        "institucion",
        "usuario",
        "contrasena",
        "categoria",
        "sitio_web",
        "observaciones",
    )
    if campo not in campos_permitidos:
        print("El campo seleccionado no es válido.")
        return
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute(
        f"UPDATE credenciales SET {campo} = ? WHERE id = ?", (valor, id_credencial)
    )

    conexion.commit()
    conexion.close()


def eliminar_credencial(id_credencial):
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM credenciales WHERE id = ?", (id_credencial,))
    conexion.commit()
    conexion.close()
