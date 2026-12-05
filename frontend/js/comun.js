/* =====================================================================
   Funciones que comparten todas las páginas.

   Regla de seguridad: los datos que vienen del servidor NUNCA se escriben
   con innerHTML. Todo se crea con la función h(), que usa textContent, así
   un dato malicioso dentro de un lote no puede ejecutar código (XSS).
   ===================================================================== */

// ---------------------------------------------------------------------
// 1. Llamadas a la API
// ---------------------------------------------------------------------
export class ErrorApi extends Error {
  constructor(mensaje, estado, errores = []) {
    super(mensaje);
    this.estado = estado;     // código HTTP (0 si no hubo conexión)
    this.errores = errores;   // lista de problemas, cuando el servidor la envía
  }
}

/** Llama a un endpoint de /api y devuelve el JSON. Lanza ErrorApi si algo falla. */
export async function api(ruta, { metodo = "GET", cuerpo } = {}) {
  const opciones = { method: metodo, headers: {} };
  if (cuerpo !== undefined) {
    opciones.headers["Content-Type"] = "application/json";
    opciones.body = JSON.stringify(cuerpo);
  }
  let respuesta;
  try {
    respuesta = await fetch("/api" + ruta, opciones);
  } catch {
    throw new ErrorApi("No se pudo conectar con el servidor. Verifique que esté encendido.", 0);
  }
  if (respuesta.status === 204) return null;
  let datos = null;
  try { datos = await respuesta.json(); } catch { /* respuesta sin JSON */ }
  if (!respuesta.ok) {
    const mensaje = typeof datos?.detail === "string" ? datos.detail : `El servidor respondió con el error ${respuesta.status}.`;
    throw new ErrorApi(mensaje, respuesta.status, Array.isArray(datos?.errores) ? datos.errores : []);
  }
  return datos;
}

// ---------------------------------------------------------------------
// 2. Crear elementos de forma segura
// ---------------------------------------------------------------------
function aplicarAtributos(elemento, atributos) {
  for (const [clave, valor] of Object.entries(atributos || {})) {
    if (valor === null || valor === undefined || valor === false) continue;
    if (clave === "style") Object.assign(elemento.style, valor);                 // estilos como objeto
    else if (clave.startsWith("on")) elemento.addEventListener(clave.slice(2), valor); // onclick, onchange...
    else if (clave === "value" && "value" in elemento) elemento.value = valor;
    else if (valor === true) elemento.setAttribute(clave, "");
    else elemento.setAttribute(clave, valor);
  }
}

function agregarHijos(elemento, hijos) {
  for (const hijo of hijos.flat(Infinity)) {
    if (hijo === null || hijo === undefined || hijo === false) continue;
    elemento.append(hijo instanceof Node ? hijo : document.createTextNode(String(hijo)));
  }
}

/** Crea un elemento HTML: h("a", {href: "/carga", class: "boton"}, "Cargar lote"). */
export function h(etiqueta, atributos, ...hijos) {
  const elemento = document.createElement(etiqueta);
  aplicarAtributos(elemento, atributos);
  agregarHijos(elemento, hijos);
  return elemento;
}

/** Igual que h() pero para elementos SVG (las gráficas de columnas). */
export function svg(etiqueta, atributos, ...hijos) {
  const elemento = document.createElementNS("http://www.w3.org/2000/svg", etiqueta);
  aplicarAtributos(elemento, atributos);
  agregarHijos(elemento, hijos);
  return elemento;
}

/** Reemplaza todo el contenido de un elemento. */
export function poner(elemento, ...hijos) {
  elemento.replaceChildren();
  agregarHijos(elemento, hijos);
  return elemento;
}

export const porId = (id) => document.getElementById(id);

/** Lee un parámetro de la dirección: /resultados?lote=3 -> parametro("lote") === "3". */
export const parametro = (nombre) => new URLSearchParams(location.search).get(nombre);

// ---------------------------------------------------------------------
// 3. Formatos
// ---------------------------------------------------------------------
export const pesos = (valor) => "$" + Math.round(valor || 0).toLocaleString("es-CO");
export const numero = (valor) => (valor || 0).toLocaleString("es-CO");
export const porcentaje = (valor) => (valor || 0).toLocaleString("es-CO", { maximumFractionDigits: 1 }) + " %";
/** Elige singular o plural: contar(1, "lote cargado", "lotes cargados") -> "lote cargado". */
export const contar = (cantidad, singular, plural) => (cantidad === 1 ? singular : plural);

/** "2026-06-11" -> "11/06/2026" (sin crear un objeto Date, para no correr la fecha por la zona horaria). */
export function fechaCorta(texto) {
  if (!texto) return "—";
  const [anio, mes, dia] = texto.slice(0, 10).split("-");
  return `${dia}/${mes}/${anio}`;
}

const MESES = ["ene.", "feb.", "mar.", "abr.", "may.", "jun.", "jul.", "ago.", "sep.", "oct.", "nov.", "dic."];
/** "2026-06" -> "jun. 2026". */
export function periodoLegible(periodo) {
  const [anio, mes] = (periodo || "").split("-");
  return MESES[Number(mes) - 1] ? `${MESES[Number(mes) - 1]} ${anio}` : periodo || "—";
}

export const TIPOS_LOTE = { general: "General", linea_base: "Línea base", piloto: "Piloto" };
export const GRUPOS = { FA: "Facturación y codificación", TA: "Tarifas", SO: "Soportes", AU: "Autorizaciones" };

const ESTADOS = {
  apta: ["ok", "Lista para radicar"],
  con_inconsistencias: ["mal", "Por corregir"],
  sin_validar: ["espera", "Sin validar"],
  validado: ["ok", "Validado"],
  cargado: ["espera", "Sin validar"],
};
/** Píldora de color con el estado de una factura o de un lote (siempre con texto). */
export function pildoraEstado(estado) {
  const [clase, texto] = ESTADOS[estado] || ["espera", estado];
  return h("span", { class: "pildora " + clase }, texto);
}

export const etiquetaRegla = (codigo) => h("span", { class: "regla " + claseGrupo(codigo) }, codigo);

// ---------------------------------------------------------------------
// 4. Encabezado, navegación y pie (iguales en todas las páginas)
// ---------------------------------------------------------------------
// Iconos de trazo (24×24) del menú y de las ayudas.
const ICONOS = {
  inicio: "M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z",
  carga: "M12 16V4M7 9l5-5 5 5M4 20h16",
  resultados: "M9 11l3 3 8-8M20 12v7a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h11",
  reportes: "M4 20V10M10 20V4M16 20v-7M22 20H2",
  evaluacion: "M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18M12 8a4 4 0 1 0 0 8a4 4 0 1 0 0-8",
  "linea-base": "M3 17l6-6 4 4 8-8M15 7h6v6",
  reglas: "M4 6h16M4 12h10M4 18h6",
  contratos: "M7 3h7l5 5v13H7zM14 3v5h5",
  escudo: "M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z",
  ayuda: "M12 21a9 9 0 1 0 0-18a9 9 0 1 0 0 18M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17.5h.01",
  candado: "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 0 1 7 0V11",
  arreglo: "M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z",
};
export function icono(nombre) {
  return svg("svg", { viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": 2, "stroke-linecap": "round", "stroke-linejoin": "round", "aria-hidden": "true" },
    svg("path", { d: ICONOS[nombre] }));
}

// Menú lateral agrupado: [título del grupo, [[clave, ruta, texto]]]
const MENU = [
  ["Revisar facturas", [
    ["inicio", "/", "Inicio"],
    ["carga", "/carga", "Cargar lote"],
    ["resultados", "/resultados", "Resultados"],
    ["reportes", "/reportes", "Reportes"],
  ]],
  ["Proyecto", [
    ["evaluacion", "/evaluacion", "Evaluación"],
    ["linea-base", "/linea-base", "Impacto"],
  ]],
  ["Configuración", [
    ["reglas", "/reglas", "Reglas"],
    ["contratos", "/contratos", "Contratos y tarifas"],
  ]],
];

function logotipo() {
  // Escudo sencillo con una marca de verificación (no es el logo oficial del hospital).
  return svg("svg", { viewBox: "0 0 42 42", "aria-hidden": "true" },
    svg("rect", { x: 0, y: 0, width: 42, height: 42, rx: 12, fill: "#e11d48" }),
    svg("path", { d: "M12 21.5l6 6L30 15", fill: "none", stroke: "#fff", "stroke-width": 3.4, "stroke-linecap": "round", "stroke-linejoin": "round" }),
  );
}

// ---------------------------------------------------------------------
// Ayuda de primera vez: una caja por página que se puede cerrar.
// ---------------------------------------------------------------------
const AYUDAS = {
  inicio: ["Bienvenido a AuditaGlosas", ["Cargue un lote de facturas con su RIPS en JSON.", "Valídelo: el sistema aplica las 8 reglas de la Resolución 2284 de 2023.", "Corrija las facturas marcadas y radique solo las que quedan listas."]],
  carga: ["¿Qué hago aquí?", ["Elija el archivo JSON del lote (facturas, RIPS, soportes y autorizaciones).", "Revise el resumen y pulse «Cargar».", "Después valide el lote en Resultados."]],
  resultados: ["¿Qué hago aquí?", ["Pulse «Validar antes de radicar» si el lote aún no se ha validado.", "Filtre las facturas «Por corregir» y abra cada una para ver qué falla y cómo corregirlo.", "Imprima la lista de corrección para el equipo de facturación."]],
  reportes: ["¿Qué hago aquí?", ["Vea qué causales y qué EPS concentran más errores.", "Use los filtros para mirar un lote, una EPS o un periodo.", "Exporte los datos a CSV si los necesita en una hoja de cálculo."]],
  evaluacion: ["¿Para qué sirve esta página?", ["Comprueba si el sistema encuentra los errores que ya sabemos que existen.", "Pulse «Evaluar» o repita las 5 semillas del informe.", "Si detecta más del 95 %, la hipótesis del proyecto queda comprobada."]],
  "linea-base": ["¿Para qué sirve esta página?", ["Sirve cuando el hospital aporte sus cifras reales de glosas.", "Digite el antes (línea base) y el después (piloto).", "La prueba z dice si la reducción es real o pudo ser azar."]],
  reglas: ["¿Qué hago aquí?", ["Cada regla revisa una causal de glosa de la Resolución 2284 de 2023.", "Active o desactive las reglas sin cambiar el código.", "Vuelva a validar los lotes para aplicar los cambios."]],
  contratos: ["¿Qué hago aquí?", ["Elija una EPS para ver sus tarifas pactadas y autorizaciones.", "Edite una tarifa si el contrato cambió.", "La regla TA-01 compara cada factura con estas tarifas."]],
};

function cajaDeAyuda(pagina) {
  const ayuda = AYUDAS[pagina];
  if (!ayuda) return null;
  const clave = "ayuda-cerrada-" + pagina;
  try { if (localStorage.getItem(clave)) return null; } catch { /* sin almacenamiento: se muestra */ }
  const caja = h("section", { class: "ayuda", "aria-label": ayuda[0] },
    icono("ayuda"),
    h("div", null, h("b", null, ayuda[0]), h("ol", null, ayuda[1].map((paso) => h("li", null, paso)))),
    h("button", {
      class: "boton chico", type: "button", "aria-label": "Cerrar la ayuda",
      onclick: () => { caja.remove(); try { localStorage.setItem(clave, "1"); } catch { /* sin almacenamiento */ } },
    }, "Entendido"));
  return caja;
}

// ---------------------------------------------------------------------
// Sesión: visitante (solo mira) o equipo (puede hacer cambios)
// ---------------------------------------------------------------------
/** Estado de la sesión; se llena al cargar la página. Sin contraseña configurada, todos son «equipo». */
export const sesion = { protegido: false, equipo: true };
export const esVisitante = () => sesion.protegido && !sesion.equipo;
const PAGINAS_CON_CAMBIOS = ["carga", "resultados", "reglas", "contratos"];

async function cargarSesion() {
  try { Object.assign(sesion, await api("/sesion")); } catch { /* si falla, la página sigue igual */ }
}

const enlaceEntrar = (texto) =>
  h("a", { href: "/entrar?volver=" + encodeURIComponent(location.pathname + location.search) }, texto);

async function salir() {
  try { await api("/sesion", { metodo: "DELETE" }); } finally { location.reload(); }
}

/** Cuadro del menú que dice en qué modo está la persona. */
function cuadroDeSesion() {
  if (!sesion.protegido) return null;
  return sesion.equipo
    ? h("div", { class: "sesion-menu equipo" }, icono("candado"),
        h("span", null, h("b", null, "Sesión del equipo"), h("button", { type: "button", onclick: salir }, "Salir")))
    : h("div", { class: "sesion-menu" }, icono("candado"),
        h("span", null, h("b", null, "Modo visitante"), "Puede mirar y probar. ", enlaceEntrar("Entrar como equipo")));
}

/** Dibuja el menú lateral, la ayuda de la página y el pie. Cada página la llama una vez al cargar. */
export function montarPagina() {
  const actual = document.body.dataset.pagina;
  poner(porId("encabezado"),
    h("div", { class: "encabezado-interno" },
      h("a", { class: "marca", href: "/" }, logotipo(),
        h("span", null, "AuditaGlosas", h("small", null, "Hospital Universitario Erasmo Meoz"))),
      h("nav", { class: "navegacion", "aria-label": "Secciones" },
        MENU.map(([titulo, paginas]) => h("div", { class: "grupo-nav" },
          h("span", null, titulo),
          paginas.map(([clave, ruta, texto]) =>
            h("a", { href: ruta, "aria-current": clave === actual ? "page" : null }, icono(clave), texto))))),
      cuadroDeSesion(),
      h("p", { class: "nota-menu" }, icono("escudo"),
        "Solo datos sintéticos (Ley 1581 de 2012). No reemplaza la auditoría oficial."),
    ));
  document.body.classList.toggle("visitante", esVisitante());
  const ayuda = cajaDeAyuda(actual);
  if (ayuda) porId("contenido").prepend(ayuda);
  if (esVisitante() && PAGINAS_CON_CAMBIOS.includes(actual)) {
    porId("contenido").prepend(h("div", { class: "alerta aviso aviso-visitante" }, icono("candado"),
      h("span", null, h("b", null, "Modo visitante. "),
        "Puede ver todo, pero para cargar, validar o cambiar datos debe ", enlaceEntrar("entrar como equipo"), ".")));
  }
  poner(porId("pie"),
    "AuditaGlosas HUEM · proyecto académico de la Universidad de Pamplona · ",
    h("a", { href: "/docs" }, "Documentación de la API"));
  activarGlobos();
}

// ---------------------------------------------------------------------
// Cómo corregir cada hallazgo (una sugerencia por regla)
// ---------------------------------------------------------------------
export const CORRECCIONES = {
  "FA-01": "Verifique que el RIPS adjunto sea el de esta factura (mismo número) y vuelva a generarlo desde el DGH si no coincide.",
  "FA-02": "Ajuste el total de la factura o los servicios del RIPS para que sumen lo mismo antes de radicar.",
  "FA-03": "Incluya en el RIPS los códigos facturados que faltan, o retire de la factura los que no se prestaron.",
  "FA-04": "Corrija el código del servicio: debe tener el formato CUPS o CUM de 6 caracteres.",
  "TA-01": "Cobre el valor de la tarifa pactada en el contrato con la EPS (vea «Contratos y tarifas»).",
  "TA-02": "Confirme si el servicio está en el contrato; si no lo está, gestione la autorización o el acuerdo antes de facturarlo.",
  "SO-01": "Adjunte el soporte que exige el tipo de servicio (por ejemplo, la lectura del examen o la epicrisis).",
  "AU-01": "Registre el número de autorización que la EPS exige para este servicio.",
};
/** Clase de color del grupo de causal de una regla: "FA-01" -> "g-fa". */
export const claseGrupo = (codigo) => "g-" + String(codigo).slice(0, 2).toLowerCase();

// ---------------------------------------------------------------------
// 5. Avisos, errores y globos de ayuda
// ---------------------------------------------------------------------
/** Aviso flotante que desaparece solo. tipo: "" o "error". */
export function avisar(mensaje, tipo = "") {
  let zona = porId("avisos");
  if (!zona) {
    zona = h("div", { id: "avisos", class: "avisos", role: "status", "aria-live": "polite" });
    document.body.append(zona);
  }
  const aviso = h("div", { class: "aviso-flotante " + tipo }, mensaje);
  zona.append(aviso);
  setTimeout(() => aviso.remove(), tipo === "error" ? 8000 : 4500);
}

/** Caja roja con el mensaje de un error y, si la hay, la lista de problemas. */
export function cajaDeError(error) {
  const errores = error.errores || [];
  return h("div", { class: "alerta error", role: "alert" },
    h("b", null, error.message || "Ocurrió un error."),
    errores.length ? h("ul", null, errores.map((texto) => h("li", null, texto))) : null);
}

/** Texto centrado para cuando todavía no hay datos. */
export function vacio(titulo, texto, accion) {
  return h("div", { class: "vacio" }, h("b", null, titulo), texto, accion ? h("p", { style: { marginTop: "12px" } }, accion) : null);
}

/** Muestra un globo con el texto de `data-globo` al pasar el ratón o al enfocar con el teclado. */
function activarGlobos() {
  const globo = h("div", { class: "globo", role: "tooltip", hidden: true });
  document.body.append(globo);
  const mostrar = (objetivo, x, y) => {
    globo.textContent = objetivo.dataset.globo;
    globo.hidden = false;
    const ancho = globo.offsetWidth, alto = globo.offsetHeight;
    globo.style.left = Math.max(8, Math.min(x + 12, innerWidth - ancho - 8)) + "px";
    globo.style.top = (y - alto - 12 < 8 ? y + 16 : y - alto - 12) + "px";
  };
  const objetivoDe = (evento) => evento.target instanceof Element ? evento.target.closest("[data-globo]") : null;
  document.addEventListener("mousemove", (evento) => {
    const objetivo = objetivoDe(evento);
    if (objetivo) mostrar(objetivo, evento.clientX, evento.clientY); else globo.hidden = true;
  });
  document.addEventListener("focusin", (evento) => {
    const objetivo = objetivoDe(evento);
    if (!objetivo) return;
    const caja = objetivo.getBoundingClientRect();
    mostrar(objetivo, caja.left + caja.width / 2, caja.top);
  });
  document.addEventListener("focusout", () => { globo.hidden = true; });
  document.addEventListener("scroll", () => { globo.hidden = true; }, true);
}

/** Ejecuta la función principal de una página y muestra el error si falla. */
export async function iniciar(funcion) {
  await cargarSesion();
  montarPagina();
  try {
    await funcion();
  } catch (error) {
    console.error(error);
    porId("contenido").prepend(cajaDeError(error));
  }
}
