"""Evalúa la capacidad de detección del sistema (OE5) desde la terminal.

Usa el mismo servicio que la página «Evaluación» (app/servicios/evaluacion.py): genera un lote
sintético con errores conocidos, lo valida en una base de datos aparte, en memoria, y compara lo
detectado con lo sembrado. No toca la base de datos del sistema.

Uso (desde la carpeta `backend/`):

    python -m scripts.evaluar_deteccion                     1.000 facturas, 30 % con error, semilla 2026
    python -m scripts.evaluar_deteccion 1000 30 101         cantidad, porcentaje con error y semilla

Resultados que se informan en el trabajo de grado (Tabla 23): semillas 2026, 101, 202, 303 y 404.
"""
import sys

from app.servicios.evaluacion import evaluar_deteccion


def main() -> None:
    args = [int(a) for a in sys.argv[1:4]]
    cantidad, porcentaje, semilla = (args + [1000, 30, 2026][len(args):])[:3]
    r = evaluar_deteccion(cantidad, porcentaje, semilla)
    print(f"Semilla {semilla}: {r.facturas} facturas ({r.facturas_con_error} con error, {r.facturas_correctas} correctas)")
    print(f"  Inconsistencias sembradas: {r.sembradas}  detectadas: {r.detectadas}  "
          f"no detectadas: {r.no_detectadas}  hallazgos de más: {r.hallazgos_de_mas}")
    print(f"  Sensibilidad: {r.sensibilidad:.2%} (límite inferior 95 %: {r.limite_inferior:.2%})   "
          f"facturas correctas marcadas: {r.correctas_marcadas}")
    print(f"  Prueba frente a 95 %: z = {r.z:.2f}   valor p exacto = {r.valor_p_exacto:.2e}")
    print(f"  Tiempo de carga y validación: {r.segundos:.2f} s")
    print(f"  {r.conclusion}")


if __name__ == "__main__":
    main()
