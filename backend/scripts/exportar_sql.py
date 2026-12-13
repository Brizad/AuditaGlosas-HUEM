"""Genera los scripts SQL de la base de datos en la carpeta `database/` del repositorio.

Uso (desde la carpeta `backend/`):

    python -m scripts.exportar_sql

Crea, para SQLite y para PostgreSQL:
    01_crear_tablas.sql     tablas, llaves primarias y foráneas, índices y restricciones
    02_datos_iniciales.sql  EPS, tarifas, autorizaciones, catálogo de servicios, soportes y reglas
    03_datos_prueba.sql     lote de demostración (12 facturas sintéticas) ya validado

Todo sale de los modelos (`app/modelos.py`) y de los datos sintéticos de `data/`:
si cambian, se vuelve a correr este script. No hay datos personales reales (Ley 1581 de 2012).
"""
import os
import tempfile
from datetime import date, datetime
from pathlib import Path

CARPETA_SALIDA = Path(__file__).resolve().parents[2] / "database"

TABLAS_INICIALES = ["eps", "tarifas", "autorizaciones_requeridas", "servicios_catalogo", "soportes_requeridos", "reglas"]
TABLAS_PRUEBA = ["lotes", "facturas", "items_factura", "servicios_rips", "soportes_factura", "hallazgos"]

ENCABEZADO = """-- AuditaGlosas HUEM · {titulo}
-- Motor: {motor}
-- Generado con: python -m scripts.exportar_sql (desde backend/)
-- Datos 100 % sintéticos: no hay información personal real (Ley 1581 de 2012).

"""


def literal(valor) -> str:
    """Convierte un valor de Python en texto SQL."""
    if valor is None:
        return "NULL"
    if isinstance(valor, bool):
        return "TRUE" if valor else "FALSE"
    if isinstance(valor, (int, float)):
        return repr(valor)
    if isinstance(valor, datetime):
        return "'" + valor.strftime("%Y-%m-%d %H:%M:%S") + "'"
    if isinstance(valor, date):
        return "'" + valor.isoformat() + "'"
    return "'" + str(valor).replace("'", "''") + "'"


def main() -> None:
    # Base temporal con la carga inicial (sin el lote grande de evaluación).
    carpeta_tmp = tempfile.mkdtemp()
    os.environ["DATABASE_URL"] = f"sqlite:///{carpeta_tmp}/exportar.db"
    os.environ["LOTE_EVALUACION"] = "0"

    from sqlalchemy import select
    from sqlalchemy.dialects import postgresql, sqlite
    from sqlalchemy.schema import CreateIndex, CreateTable

    from app import modelos  # noqa: F401  (registra las tablas)
    from app.base_datos import Base, SesionLocal, crear_tablas
    from app.servicios.carga_inicial import ejecutar_carga_inicial
    from scripts.carga_inicial import validar_lote_demo

    crear_tablas()
    with SesionLocal() as sesion:
        ejecutar_carga_inicial(sesion)
        validar_lote_demo(sesion)

    tablas = {tabla.name: tabla for tabla in Base.metadata.sorted_tables}
    with SesionLocal() as sesion:
        filas = {nombre: [dict(fila._mapping) for fila in sesion.execute(select(tabla).order_by(*tabla.primary_key))]
                 for nombre, tabla in tablas.items()}

    for carpeta, motor, dialecto in (("sqlite", "SQLite 3.35 o superior", sqlite.dialect()),
                                     ("postgresql", "PostgreSQL 14 o superior", postgresql.dialect())):
        destino = CARPETA_SALIDA / carpeta
        destino.mkdir(parents=True, exist_ok=True)

        # 01: estructura
        partes = [ENCABEZADO.format(titulo="Creación de tablas, relaciones, índices y restricciones", motor=motor)]
        if carpeta == "sqlite":
            partes.append("PRAGMA foreign_keys = ON;\n\n")
        for tabla in Base.metadata.sorted_tables:
            partes.append(str(CreateTable(tabla).compile(dialect=dialecto)).strip() + ";\n\n")
            for indice in sorted(tabla.indexes, key=lambda i: i.name):
                partes.append(str(CreateIndex(indice).compile(dialect=dialecto)).strip() + ";\n")
            partes.append("\n")
        (destino / "01_crear_tablas.sql").write_text("".join(partes), encoding="utf-8", newline="\n")

        # 02 y 03: datos
        for archivo, titulo, nombres in (("02_datos_iniciales.sql", "Datos iniciales (contratos, catálogo y reglas)", TABLAS_INICIALES),
                                         ("03_datos_prueba.sql", "Datos de prueba (lote de demostración validado)", TABLAS_PRUEBA)):
            partes = [ENCABEZADO.format(titulo=titulo, motor=motor), "BEGIN;\n\n"]
            for nombre in nombres:
                if not filas[nombre]:
                    continue
                columnas = list(filas[nombre][0])
                partes.append(f"-- {nombre} ({len(filas[nombre])} filas)\n")
                for fila in filas[nombre]:
                    valores = ", ".join(literal(fila[c]) for c in columnas)
                    partes.append(f"INSERT INTO {nombre} ({', '.join(columnas)}) VALUES ({valores});\n")
                partes.append("\n")
            if carpeta == "postgresql":
                partes.append("-- Ajusta los contadores de id después de insertar con id explícito.\n")
                for nombre in nombres:
                    tabla = tablas[nombre]
                    if "id" in tabla.c and filas[nombre]:
                        partes.append(f"SELECT setval(pg_get_serial_sequence('{nombre}', 'id'), (SELECT MAX(id) FROM {nombre}));\n")
                partes.append("\n")
            partes.append("COMMIT;\n")
            (destino / archivo).write_text("".join(partes), encoding="utf-8", newline="\n")

    print(f"Scripts SQL generados en {CARPETA_SALIDA}")


if __name__ == "__main__":
    main()
