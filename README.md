# ALDABA

## Descripción del proyecto

Aldaba es un proyecto de desarrollo de software orientado
a la generación y gestión segura de contraseñas.

El proyecto nace como una iniciativa de aprendizaje
práctico de programación en Python, mediante el
desarrollo progresivo de nuevas funcionalidades.

## Objetivos del proyecto

### Objetivo general

Desarrollar progresivamente un sistema de generación y
gestión de contraseñas, aplicando conocimientos de
programación, ingeniería de software y seguridad informática.

### Objetivos específicos

- Aplicar los fundamentos de programación en Python.
- Desarrollar habilidades de lógica de programación.
- Implementar una arquitectura modular.
- Aplicar buenas prácticas de seguridad informática.
- Aprender a gestionar versiones mediante Git y GitHub.
- Evolucionar hacia una aplicación web.

## Estado actual del proyecto

**Versión:** 0.1

**Estado:** En desarrollo.

**Módulo implementado:** Generador de contraseñas.

**Interfaz:** Consola de comandos (CLI).

## Funcionalidades implementadas

- Generación aleatoria de contraseñas.
- Selección de longitud entre 4 y 16 caracteres.
- Selección de categorías de caracteres:
    - Letras mayúsculas.
    - Letras minúsculas.
    - Números.
    - Caracteres especiales.
- Inclusión de al menos un carácter de cada categoría seleccionada.
- Generación aleatoria mediante la biblioteca `secrets`.
- Mezcla aleatoria de los caracteres.
- Validación de datos ingresados por el usuario.
- Manejo de excepciones.
- Generación de nuevas contraseñas sin cambiar los parámetros.
- Modificación de los parámetros de generación.
- Menú interactivo de opciones.

## Tecnologías utilizadas

- **Lenguaje de programación:** Python 3.
- **Editor de código:** Visual Studio Code.
- **Biblioteca estándar:** secrets.
- **Control de versiones:** Git.
- **Repositorio remoto:** GitHub.
- **Documentación:** Markdown.
- **Formateador de código:** Black.

## Estructura del programa

La versión 0.1 de Aldaba utiliza una estructura modular
basada en siete funciones.

| Función | Responsabilidad |
| --- | --- |
| `mostrar_bienvenida()` | Presentar el sistema. |
| `solicitar_longitud()` | Solicitar y validar la longitud. |
| `solicitar_categoria()` | Validar la selección de una categoría. |
| `seleccionar_categorias()` | Gestionar la selección de categorías. |
| `construir_caracteres()` | Construir el conjunto de caracteres disponibles. |
| `generar_contrasena()` | Generar y mezclar los caracteres de la contraseña. |
| `mostrar_menu()` | Presentar y validar las opciones del menú. |

El programa principal coordina la ejecución de las
funciones y controla el flujo de navegación.

## Instrucciones de ejecución

### Requisitos

- Tener instalado Python 3.
- Disponer de una terminal o consola de comandos.
- Tener una copia del repositorio de Aldaba.

No se requiere instalar bibliotecas adicionales, debido a
que `secrets` forma parte de la biblioteca estándar de Python.

### Ejecutar el programa

1. Abrir una terminal.
2. Acceder a la carpeta del proyecto Aldaba.
3. Ejecutar el siguiente comando:

```bash
python main.py
```

4. Seguir las instrucciones que aparecen en pantalla.