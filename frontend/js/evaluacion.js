/* Página «Evaluación»: capacidad de detección del sistema con lotes sintéticos (OE5). */
import { api, h, svg, poner, porId, iniciar, cajaDeError, numero, porcentaje, claseGrupo, icono } from "./comun.js";
import { barras } from "./graficas.js";

const SEMILLAS_INFORME = [2026, 101, 202, 303, 404];
const NOMBRES = {
  "FA-01": "El RIPS corresponde a la factura", "FA-02": "Total = suma de servicios del RIPS",
  "FA-03": "Códigos factura ↔ RIPS", "FA-04": "Formato de los códigos",
  "TA-01": "Valor = tarifa pactada", "TA-02": "Servicio con tarifa pactada",
  "SO-01": "Soportes obligatorios", "AU-01": "Autorización cuando se exige",
};

/** Número con decimales fijos y coma decimal. */
const decimal = (valor, decimales = 2) =>
  valor.toLocaleString("es-CO", { minimumFractionDigits: decimales, maximumFractionDigits: decimales });
/** Valores p muy pequeños en notación científica: 1,9 × 10⁻⁸. */
function valorP(valor) {
  if (valor >= 0.001) return decimal(valor, 3);
  if (valor === 0) return "< 10⁻³⁰⁰";
  const exponente = Math.floor(Math.log10(valor));
  const mantisa = valor / 10 ** exponente;
  const sup = String(exponente).replace("-", "⁻").replace(/\d/g, (d) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[d]);
  return `${decimal(mantisa, 1)} × 10${sup}`;
}
const pct = (proporcion, dec = 1) => porcentaje(Number((100 * proporcion).toFixed(dec)));

function leer() {
  const valor = (id) => Number(porId(id).value);
  const cuerpo = { cantidad: valor("e-cantidad"), porcentaje_error: valor("e-porcentaje"), semilla: valor("e-semilla") };
  if (!Number.isInteger(cuerpo.cantidad) || cuerpo.cantidad < 100 || cuerpo.cantidad > 2000) throw new Error("Las facturas deben estar entre 100 y 2.000.");
  if (!Number.isInteger(cuerpo.porcentaje_error) || cuerpo.porcentaje_error < 5 || cuerpo.porcentaje_error > 60) throw new Error("El porcentaje con error debe estar entre 5 y 60.");
  if (!Number.isInteger(cuerpo.semilla) || cuerpo.semilla < 0 || cuerpo.semilla > 999999) throw new Error("La semilla debe ser un número entero entre 0 y 999.999.");
  return cuerpo;
}

function kpi(clase, rotulo, valor, nota, dibujo = "evaluacion") {
  return h("div", { class: "kpi icono " + clase }, h("span", { class: "icono-kpi" }, icono(dibujo)),
    h("div", { class: "rotulo" }, rotulo), h("div", { class: "valor" }, valor), h("div", { class: "nota" }, nota));
}

/** Anillo blanco con la sensibilidad en el centro. */
function anillo(proporcion) {
  const CIRCUNFERENCIA = 2 * Math.PI * 15.9;
  const largo = Math.max(0, Math.min(1, proporcion)) * CIRCUNFERENCIA;
  return svg("svg", { class: "anillo", viewBox: "0 0 42 42", role: "img", "aria-label": `Sensibilidad ${pct(proporcion, 2)}` },
    svg("circle", { class: "fondo", cx: 21, cy: 21, r: 15.9, fill: "none", "stroke-width": 4.5 }),
    svg("circle", { class: "lleno", cx: 21, cy: 21, r: 15.9, fill: "none", "stroke-width": 4.5, "stroke-linecap": "round",
      "stroke-dasharray": `${largo} ${CIRCUNFERENCIA - largo}`, "stroke-dashoffset": 25 }),
    svg("text", { class: "cifra", x: 21, y: 22, "text-anchor": "middle" }, pct(proporcion, 1)),
    svg("text", { class: "leyenda", x: 21, y: 27.5, "text-anchor": "middle" }, "detectado"));
}

/** Bloque grande con la respuesta a la hipótesis. */
function veredicto(aprobada, proporcion, titulo, texto, detalle) {
  return h("section", { class: "veredicto arriba" + (aprobada ? "" : " no"), role: "status" },
    anillo(proporcion),
    h("div", { class: "texto-veredicto" },
      h("span", { class: "sello" }, aprobada ? "✓ Hipótesis comprobada" : "Hipótesis sin comprobar"),
      h("h2", null, titulo), h("p", null, texto), detalle ? h("p", null, detalle) : null));
}
function dato(rotulo, valor, nota) {
  return h("div", null, h("dt", null, rotulo), h("dd", null, valor), nota ? h("span", { class: "apoyo" }, nota) : null);
}

function mostrarUno(r) {
  const reglas = h("div");
  barras(reglas, r.por_regla.map((fila) => ({
    codigo: fila.codigo,
    clase: claseGrupo(fila.codigo),
    nombre: NOMBRES[fila.codigo] || "",
    valor: fila.sembradas,
    cifra: h("b", null, `${numero(fila.detectadas)} / ${numero(fila.sembradas)}`),
    globo: `${fila.codigo} · ${NOMBRES[fila.codigo] || ""}\n${numero(fila.detectadas)} detectadas de ${numero(fila.sembradas)} sembradas`,
  })));

  poner(porId("e-resultado"),
    veredicto(r.rechaza_h0, r.sensibilidad,
      `Detectó ${numero(r.detectadas)} de ${numero(r.sembradas)} errores sembrados`,
      r.conclusion,
      `Semilla ${r.semilla} · ${numero(r.facturas)} facturas validadas en ${decimal(r.segundos)} s · ${numero(r.correctas_marcadas)} falsas alarmas.`),
    h("section", { class: "kpis arriba", "aria-label": "Resultado" },
      kpi("", "Inconsistencias sembradas", numero(r.sembradas), `en ${numero(r.facturas_con_error)} de ${numero(r.facturas)} facturas`, "contratos"),
      kpi(r.no_detectadas ? "mal" : "ok", "Detectadas", numero(r.detectadas), `${numero(r.no_detectadas)} sin detectar`, "resultados"),
      kpi(r.sensibilidad > 0.95 ? "ok" : "mal", "Sensibilidad", pct(r.sensibilidad, 2), `límite inferior 95 %: ${pct(r.limite_inferior, 1)}`, "linea-base"),
      kpi(r.correctas_marcadas ? "mal" : "ok", "Falsas alarmas", numero(r.correctas_marcadas), `de ${numero(r.facturas_correctas)} facturas correctas`, "escudo")),
    h("div", { class: "rejilla-2 arriba" },
      h("section", { class: "tarjeta" },
        h("h2", null, "Prueba de hipótesis"),
        h("p", { class: "apoyo" }, "H0: la sensibilidad es del 95 % o menos. H1: es mayor que el 95 %. Nivel de significancia: 0,05."),
        h("dl", { class: "resultado-z arriba" },
          dato("Estadístico z", decimal(r.z), "se rechaza H0 si z > 1,645"),
          dato("Valor p exacto", valorP(r.valor_p_exacto), "prueba binomial, una cola"),
          dato("Decisión", r.rechaza_h0 ? "Rechazar H0" : "No rechazar H0", r.rechaza_h0 ? "se acepta H1" : "sin evidencia suficiente"))),
      h("section", { class: "tarjeta" },
        h("h2", null, "Detección por regla"),
        h("p", { class: "apoyo" }, "Inconsistencias detectadas sobre sembradas, por regla de la Resolución 2284 de 2023."),
        reglas)),
    h("details", { class: "arriba" },
      h("summary", null, "¿Cómo se calculó?"),
      h("ol", { class: "apoyo" },
        h("li", null, `Cada inconsistencia es un par (factura, regla). Se sembraron n = ${numero(r.sembradas)} y el sistema encontró x = ${numero(r.detectadas)}.`),
        h("li", null, `Sensibilidad: p = x / n = ${decimal(r.sensibilidad, 4)}.`),
        h("li", null, `Estadístico: z = (p − 0,95) / √(0,95 × 0,05 / n) = ${decimal(r.z)}.`),
        h("li", null, `Valor p exacto: probabilidad de detectar ${numero(r.detectadas)} o más si la sensibilidad real fuera 0,95 = ${valorP(r.valor_p_exacto)}.`),
        h("li", null, `Falsas alarmas: ${numero(r.correctas_marcadas)} de ${numero(r.facturas_correctas)} facturas correctas = ${pct(r.tasa_falsas_alarmas, 2)}.`))));
}

function mostrarVarias(resultados) {
  const total = (campo) => resultados.reduce((suma, r) => suma + r[campo], 0);
  const sembradas = total("sembradas"), detectadas = total("detectadas");
  const todas = resultados.every((r) => r.rechaza_h0);
  const fila = (r) => h("tr", null,
    h("td", null, h("b", null, String(r.semilla))),
    h("td", { class: "numero" }, `${numero(r.facturas_con_error)} / ${numero(r.facturas_correctas)}`),
    h("td", { class: "numero" }, numero(r.sembradas)),
    h("td", { class: "numero" }, numero(r.detectadas)),
    h("td", { class: "numero" }, pct(r.sensibilidad, 2)),
    h("td", { class: "numero" }, numero(r.correctas_marcadas)),
    h("td", { class: "numero" }, decimal(r.z)),
    h("td", { class: "numero" }, valorP(r.valor_p_exacto)),
    h("td", { class: "numero" }, decimal(r.segundos)));
  poner(porId("e-resultado"),
    veredicto(todas, sembradas ? detectadas / sembradas : 0,
      `Detectó ${numero(detectadas)} de ${numero(sembradas)} errores en 5 lotes`,
      todas ? "En los 5 lotes se rechaza H0: la sensibilidad es mayor que el 95 %." : "En algún lote no se rechaza H0.",
      `${numero(total("correctas_marcadas"))} falsas alarmas en ${numero(total("facturas_correctas"))} facturas correctas.`),
    h("section", { class: "tarjeta arriba" },
      h("h2", null, "Resultados por lote"),
      h("div", { class: "tabla-envoltura" }, h("table", null,
        h("thead", null, h("tr", null,
          h("th", null, "Semilla"), h("th", { class: "numero" }, "Facturas con error / correctas"),
          h("th", { class: "numero" }, "Sembradas"), h("th", { class: "numero" }, "Detectadas"),
          h("th", { class: "numero" }, "Sensibilidad"), h("th", { class: "numero" }, "Falsas alarmas"),
          h("th", { class: "numero" }, "z"), h("th", { class: "numero" }, "Valor p exacto"), h("th", { class: "numero" }, "Tiempo (s)"))),
        h("tbody", null, resultados.map(fila))))));
}

async function ejecutar(accion) {
  const botones = [porId("e-ejecutar"), porId("e-cinco")];
  botones.forEach((boton) => { boton.disabled = true; });
  poner(porId("e-resultado"), h("p", { class: "apoyo arriba" }, "Generando y validando las facturas…"));
  try {
    await accion();
  } catch (error) {
    poner(porId("e-resultado"), cajaDeError(error));
  } finally {
    botones.forEach((boton) => { boton.disabled = false; });
  }
}

iniciar(async () => {
  porId("form-eval").addEventListener("submit", (evento) => {
    evento.preventDefault();
    ejecutar(async () => mostrarUno(await api("/evaluacion", { metodo: "POST", cuerpo: leer() })));
  });
  porId("e-cinco").addEventListener("click", () => ejecutar(async () => {
    const base = leer();
    const resultados = [];
    for (const semilla of SEMILLAS_INFORME) {
      poner(porId("e-resultado"), h("p", { class: "apoyo arriba" }, `Evaluando la semilla ${semilla} (${resultados.length + 1} de 5)…`));
      resultados.push(await api("/evaluacion", { metodo: "POST", cuerpo: { ...base, semilla } }));
    }
    mostrarVarias(resultados);
  }));
});
