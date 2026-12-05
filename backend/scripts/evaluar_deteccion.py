"""Evalúa la capacidad de detección del sistema (OE5).

Genera un lote sintético con errores conocidos, lo valida con el motor de reglas y compara
lo detectado con lo que el generador sembró. Usa una base de datos en memoria: no toca la
base de datos del sistema.

Uso (desde la carpeta `backend/`):

    python -m scripts.evaluar_deteccion                     1.000 facturas, 30 % con error, semilla 2026
    python -m scripts.evaluar_deteccion 1000 30 101         cantidad, porcentaje con error y semilla

Resultados que se informan en el trabajo de grado (Tabla 23): semillas 2026, 101, 202, 303 y 404.
"""
import math
import os
import sys
import time

# Base de datos en memoria: se define antes de importar la aplicación.
os.environ["DATABASE_URL"] = "sqlite://"

from app import modelos  # noqa: E402,F401  (registra las tablas)
from app.base_datos import Base, SesionLocal, motor_bd  # noqa: E402
from app.esquemas import LoteEntrada  # noqa: E402
from app.servicios.carga_inicial import ejecutar_carga_inicial  # noqa: E402
from app.servicios.catalogo_reglas import sincronizar_reglas  # noqa: E402
from app.servicios.lotes import guardar_lote  # noqa: E402
from app.servicios.validacion import validar_lote  # noqa: E402
from scripts.generar_lote import generar_lote  # noqa: E402

P0 = 0.95  # sensibilidad mínima que plantea la hipótesis


def evaluar(cantidad: int, porcentaje_error: int, semilla: int) -> dict:
    Base.metadata.drop_all(motor_bd)
    Base.metadata.create_all(motor_bd)
    lote, esperado = generar_lote(cantidad=cantidad, porcentaje_error=porcentaje_error, semilla=semilla,
                                  periodo="2026-11", prefijo="EV", nombre=f"Evaluación semilla {semilla}",
                                  tipo="general")
    with SesionLocal() as sesion:
        ejecutar_carga_inicial(sesion)
        sincronizar_reglas(sesion)
        inicio = time.time()
        guardado = guardar_lote(sesion, LoteEntrada(**lote))
        validar_lote(sesion, guardado)
        segundos = time.time() - inicio
        detectado = {f.num_factura: {h.regla_codigo for h in f.hallazgos} for f in guardado.facturas}

    # Se cuentan pares (factura, regla): cada inconsistencia sembrada debe tener su hallazgo.
    sembradas = {(f, r) for f, reglas in esperado["reglas_por_factura"].items() for r in reglas}
    halladas = {(f, r) for f, reglas in detectado.items() for r in reglas}
    con_error = set(esperado["reglas_por_factura"])
    correctas = set(detectado) - con_error
    correctas_marcadas = {f for f in correctas if detectado[f]}

    n, x = len(sembradas), len(sembradas & halladas)
    p = x / n
    z = (p - P0) / math.sqrt(P0 * (1 - P0) / n)
    p_exacto = sum(math.comb(n, k) * P0**k * (1 - P0) ** (n - k) for k in range(x, n + 1))  # P(X >= x | p = 0,95)
    return {"facturas": cantidad, "con_error": len(con_error), "correctas": len(correctas), "sembradas": n,
            "detectadas": x, "no_detectadas": len(sembradas - halladas), "hallazgos_de_mas": len(halladas - sembradas),
            "correctas_marcadas": len(correctas_marcadas), "sensibilidad": p, "z": z, "p_exacto": p_exacto,
            "segundos": segundos}


def main() -> None:
    args = [int(a) for a in sys.argv[1:4]]
    cantidad, porcentaje, semilla = (args + [1000, 30, 2026][len(args):])[:3]
    r = evaluar(cantidad, porcentaje, semilla)
    print(f"Semilla {semilla}: {r['facturas']} facturas ({r['con_error']} con error, {r['correctas']} correctas)")
    print(f"  Inconsistencias sembradas: {r['sembradas']}  detectadas: {r['detectadas']}  "
          f"no detectadas: {r['no_detectadas']}  hallazgos de más: {r['hallazgos_de_mas']}")
    print(f"  Sensibilidad: {r['sensibilidad']:.2%}   facturas correctas marcadas: {r['correctas_marcadas']}")
    print(f"  Prueba frente a 95 %: z = {r['z']:.2f}   valor p exacto = {r['p_exacto']:.2e}")
    print(f"  Tiempo de carga y validación: {r['segundos']:.2f} s")
    print("  Conclusión:", "se rechaza H0 (sensibilidad > 95 %)" if r["z"] > 1.645 and r["p_exacto"] < 0.05
          else "no se rechaza H0")


if __name__ == "__main__":
    main()
