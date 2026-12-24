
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