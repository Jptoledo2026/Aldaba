let controladorGenerador = null;
let identificadorCopiaModal = 0;

async function copiarContrasena() {
    const campo = document.getElementById("contrasena-generada");
    const mensaje = document.getElementById("mensaje-copia");

    if (campo === null || mensaje === null) {
        return;
    }

    const contrasena = campo.value;

    mensaje.textContent = "";
    mensaje.className = "";

    try {
        await navigator.clipboard.writeText(contrasena);

        mensaje.textContent = "Contraseña copiada correctamente.";
        mensaje.className = "exito";
    } catch (error) {
        mensaje.textContent = "No se pudo copiar la contraseña.";
        mensaje.className = "error";
    }
}

function visualizarContrasena() {
    const campo = document.getElementById("contrasena");
    const boton = document.getElementById("boton-visualizar");

    if (campo === null || boton === null) {
        return;
    }

    if (campo.type === "password") {
        campo.type = "text";
        boton.textContent = "Ocultar";
    } else {
        campo.type = "password";
        boton.textContent = "Mostrar";
    }
}

function abrirModalGenerador() {
    const modal = document.getElementById("modal-generador");

    if (modal === null || modal.open) {
        return;
    }

    restablecerModalGenerador();
    modal.showModal();
}

function cerrarModalGenerador() {
    const modal = document.getElementById("modal-generador");

    if (modal === null || !modal.open) {
        return;
    }

    restablecerModalGenerador();

    modal.close();
}

function restablecerModalGenerador() {
    identificadorCopiaModal++;
    cancelarPeticionGenerador();

    document.getElementById("generar-modal").disabled = false;
    document.getElementById("generar-modal").textContent = "Generar contraseña";

    document.getElementById("longitud-modal").value = "";
    document.getElementById("mayusculas-modal").checked = false;
    document.getElementById("minusculas-modal").checked = false;
    document.getElementById("numeros-modal").checked = false;
    document.getElementById("simbolos-modal").checked = false;
    document.getElementById("contrasena-modal").value = "";
    document.getElementById("resultado-modal").hidden = true;
    document.getElementById("error-modal").textContent = "";
    document.getElementById("error-modal").hidden = true;
    document.getElementById("mensaje-copia-modal").textContent = "";
    document.getElementById("mensaje-copia-modal").className = "";
    document.getElementById("usar-contrasena-modal").disabled = true;
}

function cancelarPeticionGenerador() {
    if (controladorGenerador !== null) {
        controladorGenerador.abort();
        controladorGenerador = null;
    }
}


async function generarContrasenaModal() {
    const boton = document.getElementById("generar-modal");
    const modal = document.getElementById("modal-generador");

    if (boton.disabled || !modal.open) {
        return;
    }

    const longitud = document.getElementById("longitud-modal").value;
    const mayusculas = document.getElementById("mayusculas-modal").checked;
    const minusculas = document.getElementById("minusculas-modal").checked;
    const numeros = document.getElementById("numeros-modal").checked;
    const simbolos = document.getElementById("simbolos-modal").checked;

    const parametros = {
        longitud: longitud === "" ? null : Number(longitud),
        mayusculas: mayusculas ? "S" : "N",
        minusculas: minusculas ? "S" : "N",
        numeros: numeros ? "S" : "N",
        simbolos: simbolos ? "S" : "N"
    };

    const controlador = new AbortController();
    controladorGenerador = controlador;

    boton.disabled = true;
    boton.textContent = "Generando...";

    identificadorCopiaModal++;

    document.getElementById("contrasena-modal").value = "";
    document.getElementById("resultado-modal").hidden = true;

    document.getElementById("error-modal").textContent = "";
    document.getElementById("error-modal").hidden = true;

    document.getElementById("mensaje-copia-modal").textContent = "";
    document.getElementById("mensaje-copia-modal").className = "";

    document.getElementById("usar-contrasena-modal").disabled = true;

    try {
        const respuesta = await fetch("/api/generador", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(parametros),
            cache: "no-store",
            signal: controlador.signal
        });

        const datos = await respuesta.json();

        if (controladorGenerador !== controlador || !modal.open) {
            return;
        }


        console.log("Estado HTTP:", respuesta.status);

        if (respuesta.ok &&
            validarRespuestaGenerador(datos, parametros.longitud) &&
            validarCategoriasContrasena(datos.contrasena, parametros)) {

            document.getElementById("contrasena-modal").value = datos.contrasena;
            document.getElementById("resultado-modal").hidden = false;
            document.getElementById("usar-contrasena-modal").disabled = false;

            console.log("Contraseña recibida correctamente.");
            console.log("Longitud recibida:", datos.contrasena.length);

        } else {

            let mensajeError = "El servidor devolvió una respuesta no válida.";

            if (!respuesta.ok &&
                datos !== null &&
                typeof datos === "object" &&
                !Array.isArray(datos) &&
                datos.exito === false &&
                typeof datos.error === "string" &&
                datos.error.trim() !== "") {

                mensajeError = datos.error;
            }

            document.getElementById("error-modal").textContent = mensajeError;
            document.getElementById("error-modal").hidden = false;

            console.log("Respuesta del generador rechazada.");
        }


    } catch (error) {
        if (error.name === "AbortError") {
            console.log("Petición cancelada.");

        } else if (controladorGenerador === controlador && modal.open) {

            document.getElementById("error-modal").textContent =
                "No se pudo completar la comunicación con el servidor. Por favor, intente nuevamente.";

            document.getElementById("error-modal").hidden = false;

            console.log("No se pudo completar la petición al servidor.");
        }

    } finally {
        if (controladorGenerador === controlador) {
            controladorGenerador = null;
            boton.disabled = false;
            boton.textContent = "Generar contraseña";
        }
    }
}



async function copiarContrasenaModal() {
    const campo = document.getElementById("contrasena-modal");
    const mensaje = document.getElementById("mensaje-copia-modal");
    const modal = document.getElementById("modal-generador");

    if (campo === null || mensaje === null || modal === null) {
        return;
    }

    const contrasena = campo.value;

    if (!modal.open || contrasena === "") {
        return;
    }

    const identificadorActual = ++identificadorCopiaModal;

    mensaje.textContent = "";
    mensaje.className = "";

    try {
        await navigator.clipboard.writeText(contrasena);

        if (identificadorActual !== identificadorCopiaModal ||
            !modal.open) {
            return;
        }

        mensaje.textContent = "Contraseña copiada correctamente.";
        mensaje.className = "exito";

    } catch (error) {

        if (identificadorActual !== identificadorCopiaModal ||
            !modal.open) {
            return;
        }

        mensaje.textContent = "No se pudo copiar la contraseña.";
        mensaje.className = "error";
    }
}



function usarContrasenaModal() {
    const origen = document.getElementById("contrasena-modal");
    const destino = document.getElementById("contrasena");
    const modal = document.getElementById("modal-generador");
    const boton = document.getElementById("usar-contrasena-modal");
    const botonVisualizar = document.getElementById("boton-visualizar");

    if (origen === null || destino === null || modal === null ||
        boton === null || botonVisualizar === null) {
        return;
    }

    if (!modal.open || boton.disabled || origen.value === "") {
        return;
    }

    destino.value = origen.value;

    destino.type = "password";
    botonVisualizar.textContent = "Mostrar";

    cerrarModalGenerador();
}


function validarRespuestaGenerador(datos, longitudSolicitada) {
    if (datos === null ||
        typeof datos !== "object" ||
        Array.isArray(datos)) {
        return false;
    }

    if (datos.exito !== true) {
        return false;
    }

    if (typeof datos.contrasena !== "string") {
        return false;
    }

    if (datos.contrasena.length < 4 ||
        datos.contrasena.length > 16) {
        return false;
    }

    if (datos.contrasena.length !== longitudSolicitada) {
        return false;
    }

    return true;
}


function validarCategoriasContrasena(contrasena, parametros) {

    const tieneMayusculas = /[A-Z]/.test(contrasena);
    const tieneMinusculas = /[a-z]/.test(contrasena);
    const tieneNumeros = /[0-9]/.test(contrasena);
    const tieneSimbolos = /[!@#$%&]/.test(contrasena);

    if (/[^A-Za-z0-9!@#$%&]/.test(contrasena)) {
        return false;
    }

    if (tieneMayusculas !== (parametros.mayusculas === "S")) {
        return false;
    }

    if (tieneMinusculas !== (parametros.minusculas === "S")) {
        return false;
    }

    if (tieneNumeros !== (parametros.numeros === "S")) {
        return false;
    }

    if (tieneSimbolos !== (parametros.simbolos === "S")) {
        return false;
    }

    return true;
}


function cerrarNotificacion(boton) {

    const notificacion = boton.closest(".notificacion");

    if (notificacion === null) {
        return;
    }

    notificacion.remove();
}


function iniciarNotificaciones() {

    const notificaciones = document.querySelectorAll(
        ".notificacion-success"
    );

    notificaciones.forEach(function (notificacion) {

        setTimeout(function () {

            if (notificacion.isConnected) {
                notificacion.remove();
            }

        }, 5000);

    });
}

document.addEventListener(
    "DOMContentLoaded",
    iniciarNotificaciones
);

