/* Página de inicio: portada, indicadores generales, gráficas y últimos lotes. */
import { api, h, poner, porId, iniciar, vacio, pesos, numero, porcentaje, contar } from "./comun.js";
import { barrasDeCausales, dona } from "./graficas.js";
import { tablaDeLotes } from "./lotes.js";

/** Facturas por corregir de cada EPS, con su inicial en un círculo de color. */
function listaEps(filas) {
  return h("div", { class: "lista-eps-inicio" }, filas.map((fila, indice) => {
    const validadas = fila.aptas + fila.con_inconsistencias;
    const parte = validadas ? (100 * fila.con_inconsistencias / validadas) : 0;
    return h("div", { class: "fila-eps" },
      h("span", { class: "avatar c" + (indice % 4), "aria-hidden": "true" }, (fila.eps_nombre.replace(/^EPS\s+/i, "")[0] || "E").toUpperCase()),
      h("div", null,
        h("div", { class: "linea-eps" }, h("span", null, fila.eps_nombre),
          h("span", null, h("b", null, numero(fila.con_inconsistencias)), ` de ${numero(validadas)}`)),
        h("div", { class: "riel-eps", "data-globo": `${fila.eps_nombre}\n${numero(fila.con_inconsistencias)} por corregir · ${numero(fila.aptas)} listas`, tabindex: 0 },
          h("i", { style: { width: parte + "%" } }))));
  }));
}

iniciar(async () => {
  const [datos, porEps] = await Promise.all([api("/indicadores"), api("/reportes/por-eps")]);
  const resumen = datos.resumen;
  const validadas = resumen.aptas + resumen.con_inconsistencias;

  // «Probar con el lote demo» abre el lote de demostración, si está cargado.
  const demo = datos.ultimos_lotes.find((lote) => /demostraci/i.test(lote.nombre));
  if (demo) porId("probar-demo").href = `/resultados?lote=${demo.id}`;

  // Tarjetas de indicadores
  porId("k-validadas").textContent = numero(validadas);
  porId("k-validadas-nota").textContent = resumen.sin_validar
    ? `${numero(resumen.sin_validar)} cargadas sin validar`
    : `${pesos(resumen.valor_facturado)} facturados`;
  porId("k-aptas").textContent = numero(resumen.aptas);
  porId("k-aptas-nota").textContent = validadas ? `${porcentaje(resumen.porcentaje_aptas)} de las revisadas` : "Aún no hay validaciones";
  porId("k-malas").textContent = numero(resumen.con_inconsistencias);
  porId("k-malas-nota").textContent = validadas ? `${porcentaje(resumen.porcentaje_con_inconsistencias)} de las revisadas` : "Aún no hay validaciones";
  porId("k-riesgo").textContent = pesos(resumen.valor_en_riesgo);
  porId("k-riesgo-nota").textContent = resumen.valor_en_riesgo
    ? "Se evita corrigiendo antes de radicar"
    : `de ${pesos(resumen.valor_facturado)} facturados`;

  poner(porId("minis"),
    h("span", null, h("b", null, numero(datos.total_lotes)), contar(datos.total_lotes, " lote cargado", " lotes cargados")),
    h("span", null, h("b", null, `${datos.reglas_activas} de ${datos.total_reglas}`), " reglas activas · ", h("a", { href: "/reglas" }, "configurar")),
    h("span", null, h("b", null, numero(datos.eps_registradas)), " EPS con contrato · ", h("a", { href: "/contratos" }, "ver tarifas")));

  if (!datos.total_lotes) {
    const mensaje = () => vacio("Todavía no hay lotes", "Cargue un archivo JSON con facturas y su RIPS para empezar.",
      h("a", { class: "boton primario", href: "/carga" }, "Cargar el primer lote"));
    poner(porId("g-estados"), mensaje());
    poner(porId("g-causales"), vacio("Sin hallazgos todavía", "Aparecerán aquí cuando valide un lote."));
    poner(porId("g-eps"), vacio("Sin datos", "Aparecerán aquí cuando valide un lote."));
    poner(porId("lotes"), vacio("Sin lotes", "Los lotes que cargue se listan aquí."));
    return;
  }

  dona(porId("g-estados"), resumen);
  if (datos.hallazgos_por_grupo.some((grupo) => grupo.hallazgos > 0)) {
    barrasDeCausales(porId("g-causales"), datos.hallazgos_por_grupo);
  } else {
    poner(porId("g-causales"), vacio("Sin hallazgos todavía", "Valide un lote para ver qué hay que corregir."));
  }
  const filasEps = porEps.filas.filter((fila) => fila.aptas + fila.con_inconsistencias > 0);
  poner(porId("g-eps"), filasEps.length ? listaEps(filasEps) : vacio("Sin datos", "Valide un lote para ver cada EPS."));
  poner(porId("lotes"), tablaDeLotes(datos.ultimos_lotes));
});
