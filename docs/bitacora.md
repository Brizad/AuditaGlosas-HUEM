# Bitácora del proyecto

Calendario del proyecto: 12 semanas, del **21 de septiembre** (semana 1) al **10 de diciembre de 2026** (semana 12).
El repositorio se trabajó desde una sola cuenta de GitHub del equipo (`Brizad`). Las horas planeadas de cada paquete
están en el diccionario de la EDT del documento de trabajo de grado.

| Fecha | Semana | Integrante | Actividad (paquetes EDT / historias) | Evidencia | Impedimentos | Siguiente paso |
|---|---|---|---|---|---|---|
| 21 sep – 4 oct 2026 | 1–2 | Equipo | Diagnóstico del proceso y caracterización de causales de glosa (2.1.2, 2.2.1); EDT y cronograma (1.1.1) | Anteproyecto (5 oct 2026) | Sin acceso a datos internos del HUEM | Presentar el plan |
| 8 oct 2026 | 3 | Equipo | Plan de trabajo presentado en el primer corte (hito H1) | Documento de trabajo de grado | — | Requisitos y catálogo de reglas |
| 5 – 25 oct 2026 | 3–5 | Equipo | Requisitos y catálogo de 8 reglas trazadas a la Res. 2284 (2.3.1, 2.3.2); arquitectura (3.1.1) | Documento de trabajo de grado; `docs/arquitectura.md` | — | Modelo de datos y prototipo |
| 2 – 8 nov 2026 | 7 | Equipo | Prueba de concepto con 8 reglas y lote de 12 facturas sintéticas; repositorio y tablero creados; derecho de petición enviado al HUEM el 7 nov (2.1.1, 3.3.1) | Commits del 8 nov en `main`; `index.html` | Respuesta del HUEM pendiente (10 días hábiles) | Backend del sistema |
| 15 – 16 nov 2026 | 8 | Equipo | Sistema completo: backend FastAPI, base de datos, motor de reglas, interfaz web, generador sintético, manual y 359 pruebas (HU-01 a HU-08) | Pull requests #9 a #17 | Sin datos reales: todo se prueba con datos sintéticos | Revisión e integración a `main` |
| 24 nov 2026 | 10 | Equipo | Vence el plazo del derecho de petición sin entrega de datos: se activa el plan B. Se recibe la revisión del comité | Concepto del comité (24 nov) | El HUEM no entregó la información | Reformular OE5 e hipótesis |
| 4 dic 2026 | 11 | Equipo | Evaluación de detección: 5 lotes de 1.000 facturas, 1.694 de 1.694 inconsistencias detectadas, 0 falsas alarmas (5.2.1, 5.2.2). Pull requests #9 a #17 unidos a `main`. Licencia, `.gitignore` y despliegue en Render | `backend/scripts/evaluar_deteccion.py`; historial de `main` | — | Informe final y socialización |
| 5 dic 2026 | 11 | Equipo | Mejoras de usabilidad (inicio con los tres pasos, «Cómo corregirlo» en cada hallazgo, lista de corrección imprimible); inicio de sesión con modo visitante y modo equipo; tarea que mantiene despierto el servidor de Render; diagramas BPMN del proceso actual y del propuesto (2.1.2, 3.1.1). 394 pruebas | Pull requests #19 a #22; `docs/bpmn/` | El plan gratuito de Render apaga el servidor sin visitas | Socialización |
| 10 dic 2026 | 12 | Equipo | Socialización e informe final (1.3.1, 1.3.2, 5.3.2) — *pendiente* | — | — | — |

## Medición del avance

Avance = paquetes de trabajo terminados (cumplen la definición de terminado) / 26 paquetes de la EDT.

| Corte | Paquetes terminados | Avance |
|---|---|---|
| 8 oct 2026 (H1) | 1.1.1, 2.1.2, 2.2.1 | 3 / 26 ≈ 12 % |
| 8 nov 2026 (H3) | + 1.1.2, 2.1.1, 2.3.1, 2.3.2, 3.1.1, 3.2.1, 3.3.1, 5.1.1 | 11 / 26 ≈ 42 % |
| 16 nov 2026 (código completo) | + 4.1.1, 4.1.2, 4.2.1, 4.3.1, 4.3.2, 2.2.2, 5.1.2, 5.3.1 (en ramas, sin integrar) | 11 / 26 ≈ 42 % (lo que no está en `main` no cuenta) |
| 4 dic 2026 (H4 y H5) | + los ocho anteriores integrados a `main`, 5.2.1, 5.2.2, 1.2.1 | 22 / 26 ≈ 85 % |

## Retrospectivas

**Semana 7 (prueba de concepto)**
- Qué funcionó: hacer primero un prototipo con las 8 reglas redujo el riesgo técnico de leer el RIPS en JSON.
- Qué mejorar: pedir los datos al hospital antes; el derecho de petición salió en la semana 7.
- Acción: dejar el plan B (datos sintéticos) listo desde el diseño.

**Semanas 8 a 11 (sistema y evaluación)**
- Qué funcionó: una rama y un pull request por historia de usuario; pruebas automáticas desde el primer incremento.
- Qué mejorar: los pull requests se unieron a `main` hasta el 4 de diciembre; mientras tanto `main` solo tenía el prototipo.
- Acción: proteger `main` (exige pull request) e integrar cada historia apenas pase sus pruebas.
