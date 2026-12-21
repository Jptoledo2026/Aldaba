import sqlite3

def conectar_base_datos():
    conexion = sqlite3.connect("aldaba.db")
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

def insertar_credencial(titular, institucion, usuario, contrasena,
                        categoria, sitio_web, observaciones):
    conexion = conectar_base_datos()
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO credenciales (
            titular, institucion, usuario, contrasena,
            categoria, sitio_web, observaciones
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (titular, institucion, usuario, contrasena,
          categoria, sitio_web, observaciones))

    conexion.commit()
    conexion.close()

def consultar_credenciales():
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM credenciales")

    credenciales = cursor.fetchall()

    conexion.close()

    return credenciales

def consultar_credencial(id_credencial):
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM credenciales WHERE id = ?",
        (id_credencial,)
    )

    credencial = cursor.fetchone()

    conexion.close()
    return credencial

def actualizar_titular(id_credencial, titular):
    conexion = conectar_base_datos()
    cursor = conexion.cursor()

    cursor.execute(
        "UPDATE credenciales SET titular = ? WHERE id = ?",
        (titular, id_credencial)
    )

    conexion.commit()
    conexion.close()