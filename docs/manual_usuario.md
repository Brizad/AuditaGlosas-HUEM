# Manual de usuario · AuditaGlosas HUEM

Este manual es para quien **prepara y radica las facturas**. Explica, paso a paso y sin términos técnicos, cómo
revisar un lote antes de enviarlo a la EPS.

> **Importante.** El sistema es una ayuda para encontrar errores antes de radicar. No reemplaza la auditoría oficial
> de cuentas médicas. En esta versión solo se usan **datos de prueba** (sintéticos).
>
> La versión en PDF, con los pantallazos de cada página, está en los entregables finales del proyecto.

## Contenido

1. [Para qué sirve](#1-para-qué-sirve)
2. [Entrar al sistema](#2-entrar-al-sistema)
3. [Pantalla de inicio](#3-pantalla-de-inicio)
4. [Cargar un lote de facturas](#4-cargar-un-lote-de-facturas)
5. [Validar y leer los resultados](#5-validar-y-leer-los-resultados)
6. [Ver qué corregir en una factura](#6-ver-qué-corregir-en-una-factura)
7. [Reportes y exportación a Excel](#7-reportes-y-exportación-a-excel)
8. [Evaluación de la capacidad de detección](#8-evaluación-de-la-capacidad-de-detección)
9. [Impacto con datos reales](#9-impacto-con-datos-reales)
10. [Catálogo de reglas](#10-catálogo-de-reglas)
11. [Contratos y tarifas](#11-contratos-y-tarifas)
12. [Mensajes de error frecuentes](#12-mensajes-de-error-frecuentes)
13. [Preguntas frecuentes](#13-preguntas-frecuentes)

## 1. Para qué sirve

Cuando la EPS encuentra un error en una factura, la **glosa** (la objeta) y no paga ese valor hasta que el hospital
responda. AuditaGlosas revisa las facturas **antes de radicarlas** y le dice:

- cuáles están **listas para radicar**,
- cuáles hay que **corregir** y cómo,
- cuánto dinero está **en riesgo de glosa**.

El flujo de trabajo es siempre el mismo:

**Cargar el lote → Validar con las 8 reglas → Corregir lo que el sistema señala → Radicar.**

## 2. Entrar al sistema

Abra el navegador (Edge, Chrome o Firefox) y escriba la dirección del sistema:
**https://auditaglosas-huem.onrender.com**. Si el sistema estaba sin uso, la primera vez puede tardar unos segundos
en abrir.

A la izquierda está el menú, agrupado en tres partes:

| Grupo | Opciones | Para qué |
|---|---|---|
| **Revisar facturas** | Inicio, Cargar lote, Resultados, Reportes | El trabajo diario |
| **Proyecto** | Evaluación, Impacto | Medir qué tan bien detecta el sistema |
| **Configuración** | Reglas, Contratos y tarifas | Lo que el sistema usa para revisar |

En cada página hay un recuadro **«¿Qué hago aquí?»** con los pasos. Pulse **Entendido** para ocultarlo.

### Modo visitante y modo equipo

El sistema tiene dos modos:

- **Modo visitante** (sin contraseña): puede ver todo, abrir los lotes y las facturas, y probar la página
  **Evaluación**. No puede cargar, validar, borrar ni cambiar reglas o contratos. Arriba aparece un aviso amarillo.
- **Modo equipo** (con contraseña): puede hacer todo.

Para entrar como equipo:

1. Pulse **Entrar como equipo** en el aviso amarillo o en el recuadro de la parte de abajo del menú.
2. Escriba el **usuario** y la **contraseña** que le entregó el responsable del sistema y pulse **Entrar**.
3. Abajo, en el menú, verá **Sesión del equipo**. Para terminar pulse **Salir**.

Si la contraseña es incorrecta, el sistema lo avisa en rojo. Después de **5 intentos fallidos** debe esperar unos
minutos. La sesión dura 8 horas.

## 3. Pantalla de inicio

- **Los tres pasos:** cargar el lote, validar con 8 reglas, corregir y radicar. **Cargar un lote** lo lleva al
  formulario y **Probar con el lote demo** abre un lote de ejemplo.
- **Tarjetas:** facturas revisadas, listas para radicar, por corregir y **dinero en riesgo de glosa**.
- **Estado de las facturas:** el anillo muestra qué porcentaje está listo para radicar.
- **¿Qué hay que corregir?:** qué tipo de error se repite más (facturación, tarifas, soportes o autorizaciones).
- **Por EPS:** cuántas facturas de cada EPS hay que corregir.
- **Últimos lotes:** haga clic en el nombre de un lote para ver sus resultados.

## 4. Cargar un lote de facturas

1. Entre a **Cargar lote**.
2. **Elija el archivo:** haga clic en el recuadro punteado (o arrastre el archivo hasta él) y elija el archivo
   **.json** del lote. Aparece un aviso con la cantidad de facturas que encontró.
3. **Describa el lote:**
   - **Nombre del lote:** uno que le permita reconocerlo, por ejemplo «Radicación junio EPS Alfa».
   - **Tipo:** deje **General** para el trabajo diario. *Línea base* y *Piloto* solo se usan para medir el impacto
     con datos reales (sección 9).
   - **Periodo:** el mes de las facturas. Si lo deja vacío, se toma de las fechas de las facturas.
   - **Validar al cargar:** déjelo marcado para que el sistema revise el lote de una vez.
4. Pulse **Cargar lote**. El sistema lo lleva directo a los resultados.

### ¿Qué archivo se sube?

Un archivo JSON con la lista de facturas. Cada factura trae sus datos, sus ítems, los nombres de los soportes que
la acompañan y su **RIPS** (el mismo JSON de la Resolución 2275 de 2023). En la misma pantalla, el enlace
**«¿Qué estructura debe tener el archivo?»** muestra un ejemplo. También puede abrir `data/lote_demo.json` del
repositorio como guía.

Un lote admite hasta **5.000 facturas** y el archivo hasta **20 MB**.

### Lotes ya cargados

Debajo del formulario está la lista de lotes. **Ver** abre sus resultados. **Eliminar** borra el lote con todas sus
facturas y hallazgos (el sistema pide confirmación; no se puede deshacer).

> **Privacidad.** El sistema no guarda el documento del paciente que viene en el RIPS: lo descarta al leer el
> archivo (Ley 1581 de 2012).

## 5. Validar y leer los resultados

1. Entre a **Resultados** y elija el lote en la lista de arriba.
2. Si el lote aún no se ha revisado, pulse **Validar antes de radicar**. Si ya se validó, el botón dice
   **Validar de nuevo** (úselo después de cambiar tarifas o de encender o apagar reglas).
3. Lea el resultado:
   - **Tarjetas:** facturas analizadas, listas para radicar, por corregir y dinero en riesgo de glosa.
   - **Estado de las facturas del lote:** la barra verde son las listas y la naranja las que hay que corregir.
   - **Hallazgos por grupo de causal** y **Facturas por corregir por EPS:** dónde están los problemas.
4. En la tabla **Resultado por factura** cada fila dice el estado:
   - **Lista para radicar** (verde): no se encontró ningún problema con las reglas activas.
   - **Por corregir** (naranja): tiene al menos una inconsistencia. Se ven las reglas incumplidas y el valor en
     riesgo.
5. Use **Estado** y **Buscar** para filtrar la tabla (por ejemplo, escriba `TA-01` para ver los errores de tarifa).
6. **Exportar CSV** descarga el resultado para abrirlo en Excel.

### Lista de corrección para imprimir

Pulse **Imprimir lista de corrección**. Sale una hoja con solo las facturas por corregir, qué corregir en cada una y
una casilla para marcarlas a medida que se arreglan.

## 6. Ver qué corregir en una factura

Haga clic en el número de una factura.

- **Qué corregir antes de radicar:** un recuadro por cada problema, con la regla, la explicación, el valor en
  riesgo y, en verde, **«Cómo corregirlo»**.
- **Lo que cobra la factura** y **Lo que reporta el RIPS:** las dos tablas, lado a lado, para comparar códigos y
  valores.
- **Soportes adjuntos:** los soportes que declaró la factura.

### Qué significa cada regla y cómo corregirla

| Regla | Qué encontró el sistema | Qué hacer antes de radicar |
|---|---|---|
| **FA-01** El RIPS no corresponde a la factura | El número de factura que trae el RIPS es distinto al de la factura | Generar de nuevo el RIPS con el número correcto. Este error causa la **devolución** de toda la cuenta |
| **FA-02** Valor total distinto a la suma del RIPS | El total de la factura no es igual a la suma de los servicios del RIPS | Revisar qué servicio falta, sobra o tiene el valor mal digitado |
| **FA-03** Códigos distintos entre factura y RIPS | Un código está en la factura y no en el RIPS, o al revés | Dejar el mismo código en los dos lados |
| **FA-04** Código con formato inválido | El código de una consulta o procedimiento no tiene 6 caracteres válidos | Corregir el código según la codificación vigente (CUPS o CUM) |
| **TA-01** Tarifa distinta a la pactada | Se cobró un valor distinto al del contrato con esa EPS | Ajustar el valor al pactado. Si el contrato cambió, actualizar la tarifa en *Contratos y tarifas* |
| **TA-02** Servicio sin tarifa pactada | El servicio no está en el contrato con esa EPS | Confirmar si está contratado; si lo está, agregar su tarifa en *Contratos y tarifas* |
| **SO-01** Soporte obligatorio faltante | Falta el soporte que exige ese tipo de servicio (resultado de laboratorio, lectura del examen, fórmula médica) | Adjuntar el soporte y declararlo en la factura |
| **AU-01** Falta número de autorización | La EPS exige autorizar ese servicio y el RIPS no trae el número | Registrar el número de autorización en el RIPS |

### ¿Por qué el valor en riesgo a veces es menor que la suma de los hallazgos?

Un mismo servicio puede tener dos problemas (por ejemplo, sin soporte **y** sin autorización). Cada hallazgo
muestra su valor, pero el riesgo total de la factura **nunca supera lo facturado**: no se puede glosar más de lo
que se cobró. El sistema lo explica en la misma pantalla.

## 7. Reportes y exportación a Excel

1. Entre a **Reportes**.
2. Use los filtros de arriba (**Lote**, **Periodo**, **Tipo de lote**). Aplican a toda la página y al archivo que
   se exporta. **Quitar filtros** vuelve a mostrar todo.
3. **Por grupo de causal:** cuántos hallazgos generó cada grupo y cada regla, en cuántas facturas y por qué valor.
4. **Por EPS:** cuántas facturas de cada EPS están listas o hay que corregir, y el valor en riesgo.
5. Pulse **Exportar CSV**. El archivo se abre en Excel: trae una fila por cada hallazgo.

## 8. Evaluación de la capacidad de detección

Esta página comprueba la hipótesis del proyecto: **el sistema detecta más del 95 % de las inconsistencias**. Se puede
usar en modo visitante y no cambia ningún dato.

1. Entre a **Evaluación**.
2. Deje los valores del formulario (**Facturas del lote**, **% de facturas con error** y **Semilla**) o cámbielos.
3. Pulse **Evaluar**. El sistema crea un lote de facturas sintéticas, les siembra errores conocidos de las 8 reglas
   y compara lo que encontró con lo que se sembró.
4. Lea el resultado:
   - **Veredicto:** el porcentaje detectado y si se acepta la hipótesis.
   - **Tarjetas:** inconsistencias sembradas, detectadas, sensibilidad y falsas alarmas.
   - **Prueba de hipótesis:** el estadístico z y el valor p exacto.
   - **Detección por regla:** cuántos errores de cada regla se sembraron y cuántos se encontraron.
5. **Repetir las 5 semillas del informe** vuelve a correr los cinco conjuntos del trabajo de grado
   (1.694 de 1.694 inconsistencias detectadas).

Debajo, **«¿Cómo se calculó?»** explica la operación paso a paso.

## 9. Impacto con datos reales

Esta página queda lista para cuando el hospital tenga datos reales. Compara el **porcentaje de facturas glosadas**
antes de usar el sistema (**línea base**) con el porcentaje después de usarlo (**piloto**), con una prueba z.

1. Cargue el lote del **antes** con el tipo **Línea base** y el del **después** con el tipo **Piloto** (sección 4).
   Valídelos.
2. Entre a **Impacto** y pulse **Usar las cifras de los lotes**, o **digite** las cifras reales del hospital (cuántas
   facturas se radicaron y cuántas fueron glosadas en cada periodo). Solo se digitan totales, nunca datos de
   pacientes.
3. Pulse **Calcular**.

| Dato | Qué significa |
|---|---|
| **Línea base / Piloto** | Porcentaje de facturas glosadas en cada grupo |
| **Diferencia** | Cuántos puntos porcentuales bajó (o subió) el piloto |
| **Estadístico z** | Qué tan grande es la diferencia frente a lo que se esperaría por azar |
| **Valor p** | Probabilidad de ver una diferencia así si en realidad nada hubiera cambiado |

- **Recuadro verde:** el valor p es menor que el nivel de significancia (0,05). La reducción no se explica por el
  azar.
- **Recuadro amarillo:** con esas cantidades, la diferencia podría deberse al azar. Hacen falta más facturas o una
  diferencia mayor para afirmarlo.

> **¿Qué cuenta como factura glosada?** Mientras no haya respuesta de la EPS, se cuenta como glosada la factura en la
> que el sistema encontró al menos una inconsistencia.

## 10. Catálogo de reglas

Cada regla tiene un interruptor. **Activa** significa que se aplica al validar; **Inactiva**, que se salta.

1. Entre a **Reglas** y mueva el interruptor de la regla (solo en modo equipo).
2. El cambio vale **desde la siguiente validación**. Para verlo en un lote ya validado, ábralo en **Resultados** y
   pulse **Validar de nuevo**.

Apague una regla solo cuando no aplique (por ejemplo, si una EPS deja de exigir un requisito). Con una regla
apagada, el sistema deja de avisar ese tipo de error.

## 11. Contratos y tarifas

Aquí está lo pactado con cada EPS. Las reglas de tarifas (TA-01, TA-02) y de autorizaciones (AU-01) comparan contra
estos datos. En esta versión las EPS y las tarifas son de prueba: no corresponden a contratos reales del HUEM.

- **Elegir una EPS:** haga clic en su nombre, a la izquierda.
- **Cambiar una tarifa:** escriba el nuevo valor y pulse **Guardar** en esa fila.
- **Exigir o no autorización:** mueva el interruptor de la columna *Autorización*.
- **Agregar una tarifa:** escriba el código del servicio y el valor en *Agregar tarifa*.
- **Crear una EPS:** use el formulario *Nueva EPS* (código sin espacios ni tildes, por ejemplo `EPS-DELTA`).
- **Eliminar una EPS:** solo se puede si no tiene facturas cargadas.
- **Catálogo de servicios** (abajo): el *tipo* de cada servicio define qué soporte exige la regla SO-01.

Los cambios valen desde la siguiente validación: vuelva a validar el lote para ver el efecto.

## 12. Mensajes de error frecuentes

| Mensaje | Qué pasó | Qué hacer |
|---|---|---|
| «Está en modo visitante…» | Intentó cargar, validar o cambiar algo sin entrar como equipo | Entrar como equipo (sección 2) |
| «Usuario o contraseña incorrectos» | Los datos de entrada no coinciden | Revisarlos; después de 5 intentos espere unos minutos |
| «El archivo no es un JSON válido» | El archivo está dañado o no es un JSON | Volver a exportarlo desde el sistema de facturación |
| «Factura n.º 4 (FV-1004) → valorTotal: falta este campo obligatorio» | A esa factura le falta un dato | Completar el dato. El mensaje dice la factura y el campo exactos |
| «… debe ser un número» | Un valor viene como texto | Corregir el valor en el archivo |
| «Factura n.º 7 (FV-1001): está repetida dentro del lote» | El mismo número de factura aparece dos veces | Dejar una sola |
| «Factura n.º 2 (FV-1002): la EPS «…» no está registrada» | El lote trae una EPS que el sistema no conoce | Crearla primero en *Contratos y tarifas* |
| «El archivo es demasiado grande (máximo 20 MB)» | El lote supera el límite | Dividirlo en varios lotes |
| «No se pudo conectar con el servidor» | El sistema está apagado o no hay red | Esperar unos segundos y recargar; si sigue, avisar al responsable |

Cuando un archivo tiene errores de estructura **no se carga nada**: corrija y vuelva a subirlo. En cambio, una
factura con un dato equivocado (un código mal escrito, un valor distinto al pactado) **sí se carga**: justamente eso
es lo que el sistema reporta al validar.

## 13. Preguntas frecuentes

**¿Puedo validar un lote varias veces?**
Sí. Cada validación borra los hallazgos anteriores de ese lote y los calcula de nuevo con las reglas y las tarifas
vigentes en ese momento.

**Corregí la factura en el sistema de facturación. ¿Cómo lo veo aquí?**
Exporte de nuevo el lote y cárguelo. Puede eliminar el lote anterior desde *Cargar lote*.

**Una factura salió lista para radicar. ¿Ya no la van a glosar?**
El sistema revisa las ocho reglas del catálogo. Reduce el riesgo, pero la EPS puede glosar por otras causas
(pertinencia médica o cobertura, por ejemplo) que esta versión no revisa.

**¿El sistema guarda datos de los pacientes?**
No. Guarda las facturas, los códigos de servicios y los valores. El documento del paciente se descarta al leer el
archivo (Ley 1581 de 2012).

**¿Se puede usar desde el celular?**
Sí, las pantallas se acomodan a pantallas pequeñas. Las tablas anchas se desplazan con el dedo hacia los lados.
