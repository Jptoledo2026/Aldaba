# ALDABA- Versión 0.3
## Novedades de la versión 0.3

- Incorporación de SQLite como motor de base de datos.
- Creación del módulo `base_datos.py` para gestionar la persistencia de información.
- Creación automática de la base de datos y de la tabla de credenciales.
- Almacenamiento persistente de credenciales.
- Generación automática de identificadores únicos y autoincrementales.
- Implementación de operaciones CRUD mediante sentencias SQL:
  - **CREATE:** registro de nuevas credenciales.
  - **READ:** consulta general e individual de credenciales.
  - **UPDATE:** modificación de credenciales existentes.
  - **DELETE:** eliminación de credenciales.
- Utilización de consultas parametrizadas y validación de los campos modificables.
- Optimización de las consultas del listado general.
- Gestión de rutas absolutas mediante la biblioteca `pathlib`.
- Exclusión de la base de datos y archivos temporales del seguimiento de Git mediante `.gitignore`.
- Pruebas de integración, navegación y persistencia de información.
## Novedades de la versión 0.2

- Modularización del código fuente.
- Incorporación del módulo de gestión de credenciales.
- Implementación de las operaciones CRUD:
  - Creación de credenciales.
  - Consulta de credenciales.
  - Edición de credenciales.
  - Eliminación de credenciales.
- Asignación automática de identificadores únicos durante la ejecución.
- Visualización de contraseñas bajo solicitud del usuario.
- Validación de campos obligatorios y opcionales.
- Confirmación previa a la eliminación de credenciales.
- Mejoramiento de la navegación entre menús.

- ## Limitaciones de la versión actual

- Interfaz de usuario basada en consola.
- Ausencia de autenticación y gestión de usuarios.
- Almacenamiento de contraseñas sin cifrado.
- Ausencia de mecanismos de recuperación de cuentas.
- Base de datos local, sin sincronización entre dispositivos.
- Manejo de excepciones de base de datos pendiente de implementación.
- Ausencia de mecanismos automatizados de respaldo y recuperación de información.

Esta versión tiene fines educativos y de desarrollo. No debe utilizarse para almacenar credenciales reales hasta implementar y validar los mecanismos de seguridad correspondientes.

## Limitaciones de la versión 0.2

- Almacenamiento temporal de credenciales en memoria.
- Pérdida de la información al finalizar la ejecución.
- Ausencia de una base de datos.
- Ausencia de cifrado de las credenciales.
- Ausencia de autenticación de usuarios.
- Interfaz basada en consola.

Esta versión tiene fines educativos y debe utilizarse
exclusivamente con datos ficticios.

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

## Roadmap de desarrollo

| Versión | Funcionalidad principal | Estado |
| --- | --- | --- |
| 0.1 | Generador de contraseñas | Completado |
| 0.2 | Gestión de credenciales (CRUD) | Pendiente |
| 0.3 | Persistencia de datos con SQLite | Pendiente |
| 0.4 | Desarrollo de la aplicación web | Pendiente |
| 0.5 | Gestión de usuarios y autenticación | Pendiente |
| 0.6 | Implementación de seguridad | Pendiente |
| 0.7 | Funcionalidades complementarias | Pendiente |
| 0.8 | Administración del sistema | Pendiente |
| 0.9 | Pruebas integrales y optimización | Pendiente |
| 1.0 | Primera versión de uso interno | Pendiente |

## Autor

**Juan Pablo Toledo**

Proyecto personal de aprendizaje y desarrollo de software,
orientado a la aplicación práctica de conocimientos de
programación e ingeniería en inteligencia artificial.

## Historial de versiones

### Versión 0.1 - Diciembre de 2026

- Desarrollo del generador de contraseñas.
- Implementación de validaciones.
- Incorporación del menú interactivo.
- Refactorización del código en siete funciones.
- Documentación inicial del proyecto.