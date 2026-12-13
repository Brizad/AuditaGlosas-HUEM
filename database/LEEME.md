# Scripts de base de datos · AuditaGlosas HUEM

Hay una versión de los scripts para cada motor:

| Carpeta | Motor | Uso |
|---|---|---|
| `sqlite/` | SQLite 3.35 o superior | Demo en línea (Render) y ejecución local |
| `postgresql/` | PostgreSQL 14 o superior (probado en 16) | Propuesto para el hospital (producción) |

Los datos son **100 % sintéticos**. No hay tabla de pacientes ni datos personales reales (Ley 1581 de 2012).

## Archivos (se ejecutan en este orden)

1. `01_crear_tablas.sql`: crea las 12 tablas con sus llaves primarias y foráneas, índices y restricciones de unicidad.
2. `02_datos_iniciales.sql`: carga 3 EPS de prueba, 19 tarifas pactadas, 3 autorizaciones exigidas, 7 servicios del catálogo, 3 soportes por tipo de servicio y las 8 reglas.
3. `03_datos_prueba.sql`: carga el lote de demostración con 12 facturas sintéticas, ya validado (9 hallazgos).

El sistema no usa vistas, procedimientos almacenados ni disparadores. Toda la lógica está en el motor de reglas (Python).

## Tablas

| Grupo | Tablas |
|---|---|
| Contratos y catálogos | `eps`, `tarifas`, `autorizaciones_requeridas`, `servicios_catalogo`, `soportes_requeridos` |
| Reglas | `reglas` |
| Lotes y resultados | `lotes`, `facturas`, `items_factura`, `servicios_rips`, `soportes_factura`, `hallazgos` |

El diccionario de datos completo está en el Manual técnico.

## Cómo crear la base de datos

**SQLite** (con Python, sin instalar nada más):

```bash
python -c "import sqlite3,sys; c=sqlite3.connect('auditaglosas.db'); [c.executescript(open(f,encoding='utf-8').read()) for f in sys.argv[1:]]" sqlite/01_crear_tablas.sql sqlite/02_datos_iniciales.sql sqlite/03_datos_prueba.sql
```

O con la consola `sqlite3`: `sqlite3 auditaglosas.db < sqlite/01_crear_tablas.sql`, y lo mismo con el 02 y el 03.

**PostgreSQL:**

```bash
createdb auditaglosas
psql -d auditaglosas -f postgresql/01_crear_tablas.sql
psql -d auditaglosas -f postgresql/02_datos_iniciales.sql
psql -d auditaglosas -f postgresql/03_datos_prueba.sql
```

Para que el sistema use PostgreSQL, se define la variable `DATABASE_URL=postgresql://usuario:clave@localhost:5432/auditaglosas` y se instala `psycopg[binary]`.

**Forma automática:** `python -m scripts.carga_inicial` (desde `backend/`) crea las tablas y carga los mismos datos sin usar estos scripts.

## Respaldo y restauración

**SQLite.** La base es un solo archivo: `backend/auditaglosas.db`.

- Respaldo: detener el servidor y copiar el archivo, o sin detenerlo: `sqlite3 backend/auditaglosas.db ".backup respaldo_AAAAMMDD.db"`.
- Restauración: detener el servidor y reemplazar `auditaglosas.db` por la copia.

**PostgreSQL.**

- Respaldo: `pg_dump -Fc -d auditaglosas -f respaldo_AAAAMMDD.dump`
- Restauración: `pg_restore --clean --if-exists -d auditaglosas respaldo_AAAAMMDD.dump`

Se recomienda un respaldo diario y guardar las copias fuera del servidor.

**Ojo con la demo en Render:** el plan gratis borra el archivo SQLite cada vez que el servicio se reinicia. Al arrancar, `carga_inicial` vuelve a cargar los datos de prueba, pero los lotes subidos a mano se pierden. Por eso, para el hospital se propone PostgreSQL.

## Volver a generar los scripts

Si cambian los modelos (`backend/app/modelos.py`) o los datos de `data/`, se ejecuta desde `backend/`:

```bash
python -m scripts.exportar_sql
```
