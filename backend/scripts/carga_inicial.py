"""Carga los datos sintéticos de `data/` en la base de datos.

Uso (desde la carpeta `backend/`):

    python -m scripts.carga_inicial              Crea las tablas y carga lo que falte
    python -m scripts.carga_inicial --reiniciar  Borra TODO y vuelve a cargar desde cero

Además del lote demo, carga el conjunto de evaluación de la semilla 2026 (1.000 facturas sintéticas, el mismo del
informe), para que la demostración en línea muestre esos resultados. Con LOTE_EVALUACION=0 no se carga.
"""
import argparse
import os

from sqlalchemy import select

from app.base_datos import Base, SesionLocal, crear_tablas, motor_bd
from app.constantes import ESTADO_LOTE_VALIDADO
from app.modelos import Lote
from app.servicios.carga_inicial import NOMBRE_LOTE_DEMO, ejecutar_carga_inicial
from app.servicios.catalogo_reglas import sincronizar_reglas
from app.servicios.validacion import validar_lote


def validar_lote_demo(sesion) -> str:
    """Deja el lote de demostración validado, para que la demo muestre resultados al abrirla."""
    sincronizar_reglas(sesion)
    lote = sesion.scalar(select(Lote).where(Lote.nombre == NOMBRE_LOTE_DEMO))
    if lote is None:
        return "no hay lote de demostración"
    if lote.estado == ESTADO_LOTE_VALIDADO:
        return "ya estaba validado"
    validar_lote(sesion, lote)
    return "validado"


NOMBRE_LOTE_EVALUACION = "Evaluación semilla 2026 (1.000 facturas)"


def cargar_lote_evaluacion(sesion) -> str:
    """Carga y valida el conjunto de evaluación de la semilla 2026, si no estaba."""
    if os.environ.get("LOTE_EVALUACION", "1") == "0":
        return "omitido (LOTE_EVALUACION=0)"
    if sesion.scalar(select(Lote).where(Lote.nombre == NOMBRE_LOTE_EVALUACION)) is not None:
        return "ya existía"
    from app.esquemas import LoteEntrada
    from app.servicios.lotes import guardar_lote
    from scripts.generar_lote import generar_lote

    datos, _ = generar_lote(cantidad=1000, porcentaje_error=30, semilla=2026, periodo="2026-11", prefijo="EV",
                            nombre=NOMBRE_LOTE_EVALUACION, tipo="general")
    lote = guardar_lote(sesion, LoteEntrada(**datos))
    validar_lote(sesion, lote)
    return f"cargado y validado ({len(lote.facturas)} facturas)"


def main() -> None:
    parser = argparse.ArgumentParser(description="Carga inicial de AuditaGlosas HUEM (datos sintéticos).")
    parser.add_argument("--reiniciar", action="store_true", help="Borra todas las tablas antes de cargar.")
    opciones = parser.parse_args()

    if opciones.reiniciar:
        from app import modelos  # noqa: F401  (registra las tablas antes de borrarlas)

        Base.metadata.drop_all(motor_bd)
        print("Tablas borradas.")

    crear_tablas()
    with SesionLocal() as sesion:
        resumen = ejecutar_carga_inicial(sesion)
        validacion_demo = validar_lote_demo(sesion)
        evaluacion = cargar_lote_evaluacion(sesion)

    print("Carga inicial terminada:")
    print(f"  EPS con contrato:        {resumen['eps']}")
    print(f"  Servicios en catálogo:   {resumen['servicios_catalogo']}")
    print(f"  Lote de demostración:    {resumen['lote_demo']} ({resumen['facturas_lote_demo']} facturas nuevas)")
    print(f"  Validación del demo:     {validacion_demo}")
    print(f"  Lote de evaluación:      {evaluacion}")


if __name__ == "__main__":
    main()
