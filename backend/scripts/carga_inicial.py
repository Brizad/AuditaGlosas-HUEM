"""Carga los datos sintéticos de `data/` en la base de datos.

Uso (desde la carpeta `backend/`):

    python -m scripts.carga_inicial              Crea las tablas y carga lo que falte
    python -m scripts.carga_inicial --reiniciar  Borra TODO y vuelve a cargar desde cero
"""
import argparse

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

    print("Carga inicial terminada:")
    print(f"  EPS con contrato:        {resumen['eps']}")
    print(f"  Servicios en catálogo:   {resumen['servicios_catalogo']}")
    print(f"  Lote de demostración:    {resumen['lote_demo']} ({resumen['facturas_lote_demo']} facturas nuevas)")
    print(f"  Validación del demo:     {validacion_demo}")


if __name__ == "__main__":
    main()
