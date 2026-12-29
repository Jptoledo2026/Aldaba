let controladorGenerador = null;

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
        console.log("Éxito:", datos.exito);

        if (respuesta.ok && datos.exito === true) {

            document.getElementById("contrasena-modal").value = datos.contrasena;

            document.getElementById("resultado-modal").hidden = false;

            document.getElementById("usar-contrasena-modal").disabled = false;

            console.log("Contraseña recibida correctamente.");
            console.log("Longitud recibida:", datos.contrasena.length);

        } else {
            document.getElementById("error-modal").textContent = datos.error;

            document.getElementById("error-modal").hidden = false;

            console.log("Error:", datos.error);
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
