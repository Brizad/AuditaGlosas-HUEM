# Diagramas BPMN

El proceso de facturación y glosas del HUEM modelado con BPMN 2.0 (estándar del Object Management Group).
Los archivos `.bpmn` se abren y editan en [bpmn.io](https://demo.bpmn.io) o en Camunda Modeler.

## 1. Proceso actual

Antes de radicar solo se revisa una muestra de las cuentas. Los errores los descubre la EPS cuando ya glosó,
y el hospital tiene que buscar soportes, corregir y responder mientras el dinero sigue retenido.

![Proceso actual](1_proceso_actual.svg)

## 2. Proceso con AuditaGlosas

El sistema revisa la estructura del lote y aplica las ocho reglas a cada factura. Las que tienen hallazgos vuelven
al facturador con la forma de corregirlas, y solo se radica lo que queda listo.

![Proceso con AuditaGlosas](2_proceso_con_auditaglosas.svg)

## Cómo leerlos

| Símbolo | Significado |
|---|---|
| Círculo delgado | Inicio del proceso |
| Círculo grueso | Fin del proceso |
| Círculo doble con sobre | Se espera algo que llega de otra organización (la glosa, el pago) |
| Rectángulo con persona | Tarea que hace una persona |
| Rectángulo con engranaje | Tarea que hace el sistema solo |
| Rectángulo con sobre negro | Se envía algo a otra organización (radicar la cuenta) |
| Rombo con X | Decisión: se sigue un solo camino |
| Rombo con pentágono | Se espera y se sigue el camino del evento que llegue primero |
| Flecha continua | Orden de los pasos dentro de una organización |
| Flecha punteada | Mensaje entre organizaciones (HUEM y EPS) |
| Franja grande y carriles | La organización y los roles dentro de ella |
