/* Página «Entrar»: inicio de sesión del equipo. */
import { api, h, poner, porId, iniciar, cajaDeError, sesion, parametro } from "./comun.js";

/** Solo se vuelve a páginas del propio sistema (evita redirigir a otro sitio). */
function destino() {
  const volver = parametro("volver") || "/";
  return volver.startsWith("/") && !volver.startsWith("//") ? volver : "/";
}

iniciar(async () => {
  if (!sesion.protegido || sesion.equipo) {
    poner(porId("mensaje"), h("div", { class: "alerta ok" },
      sesion.protegido ? "Ya entró como equipo. " : "Este servidor no pide contraseña: puede hacer cambios. ",
      h("a", { href: destino() }, "Continuar")));
    porId("form-entrar").hidden = true;
    return;
  }
  porId("clave").focus();
  porId("form-entrar").addEventListener("submit", async (evento) => {
    evento.preventDefault();
    const boton = porId("boton-entrar");
    boton.disabled = true;
    try {
      await api("/sesion", { metodo: "POST", cuerpo: { usuario: porId("usuario").value, clave: porId("clave").value } });
      location.href = destino();
    } catch (error) {
      porId("clave").value = "";
      poner(porId("mensaje"), cajaDeError(error));
      boton.disabled = false;
    }
  });
});
