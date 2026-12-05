"""Evaluación de la capacidad de detección del sistema (OE5).

Responde la hipótesis del proyecto: «el sistema detecta más del 95 % de las
inconsistencias que originan glosas antes de radicar».

Cómo se mide:
1. El generador de lotes sintéticos crea facturas con la estructura del RIPS y
   siembra errores conocidos; además devuelve qué reglas debe disparar cada factura.
2. El lote se carga y se valida con el motor de reglas, igual que un lote real.
3. Se comparan los pares (factura, regla) sembrados contra los detectados.

La evaluación corre en una base de datos aparte, en memoria, que se crea y se
borra en cada ejecución: no toca los lotes ni el catálogo de reglas del sistema
(en la base de evaluación las 8 reglas están activas).

Estadística (sin librerías externas):
    sensibilidad      p = detectadas / sembradas
    prueba z          z = (p - 0,95) / raíz(0,95 × 0,05 / n)          H1: p > 0,95
    prueba exacta     valor p = P(X >= detectadas | X ~ Binomial(n, 0,95))
    límite inferior   el menor p que no se rechaza con 95 % de confianza (Clopper-Pearson unilateral)
"""
import math
import time
from dataclasses import dataclass, field
from statistics import NormalDist

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.base_datos import Base
from app.esquemas import LoteEntrada
from app.servicios.carga_inicial import ejecutar_carga_inicial
from app.servicios.catalogo_reglas import sincronizar_reglas
from app.servicios.lotes import guardar_lote
from app.servicios.validacion import validar_lote

P0 = 0.95            # sensibilidad mínima que plantea la hipótesis
ALFA = 0.05          # nivel de significancia
MAXIMO_FACTURAS = 2000
_NORMAL = NormalDist()


@dataclass(frozen=True)
class DeteccionPorRegla:
    codigo: str
    sembradas: int
    detectadas: int


@dataclass(frozen=True)
class ResultadoEvaluacion:
    semilla: int
    facturas: int
    facturas_con_error: int
    facturas_correctas: int
    sembradas: int
    detectadas: int
    no_detectadas: int
    hallazgos_de_mas: int
    correctas_marcadas: int
    sensibilidad: float
    tasa_falsas_alarmas: float
    limite_inferior: float
    z: float
    valor_p_exacto: float
    rechaza_h0: bool
    segundos: float
    conclusion: str
    por_regla: list[DeteccionPorRegla] = field(default_factory=list)


def valor_p_exacto(n: int, x: int, p0: float = P0) -> float:
    """P(X >= x) si X ~ Binomial(n, p0): qué tan raro sería detectar x o más con sensibilidad p0."""
    if n == 0:
        return 1.0
    log = [math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
           + k * math.log(p0) + (n - k) * math.log(1 - p0) for k in range(x, n + 1)]
    mayor = max(log)
    return min(1.0, math.exp(mayor) * sum(math.exp(v - mayor) for v in log))


def limite_inferior(n: int, x: int, confianza: float = 1 - ALFA) -> float:
    """Límite inferior unilateral (Clopper-Pearson) de la sensibilidad, por bisección."""
    if n == 0 or x == 0:
        return 0.0
    if x == n:
        return (1 - confianza) ** (1 / n)
    bajo, alto = 0.0, x / n
    for _ in range(60):
        medio = (bajo + alto) / 2
        if valor_p_exacto(n, x, medio) < 1 - confianza:
            bajo = medio
        else:
            alto = medio
    return bajo


def _base_de_evaluacion():
    """Base SQLite en memoria, aparte de la del sistema."""
    motor = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)

    @event.listens_for(motor, "connect")
    def _llaves(conexion, _registro):  # mismas llaves foráneas que la base del sistema
        cursor = conexion.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    from app import modelos  # noqa: F401  (registra las tablas)

    Base.metadata.create_all(motor)
    return motor, sessionmaker(bind=motor, autoflush=False, expire_on_commit=False)


def evaluar_deteccion(cantidad: int = 1000, porcentaje_error: float = 30, semilla: int = 2026) -> ResultadoEvaluacion:
    """Genera un lote sintético, lo valida y compara lo detectado con lo sembrado."""
    if not 1 <= cantidad <= MAXIMO_FACTURAS:
        raise ValueError(f"La cantidad de facturas debe estar entre 1 y {MAXIMO_FACTURAS}.")
    from scripts.generar_lote import generar_lote  # el mismo generador del paquete 2.2.2

    lote, esperado = generar_lote(cantidad=cantidad, porcentaje_error=porcentaje_error, semilla=semilla,
                                  periodo="2026-11", prefijo="EV", nombre=f"Evaluación semilla {semilla}",
                                  tipo="general")
    motor, Sesion = _base_de_evaluacion()
    try:
        with Sesion() as sesion:
            ejecutar_carga_inicial(sesion)
            sincronizar_reglas(sesion)
            inicio = time.perf_counter()
            guardado = guardar_lote(sesion, LoteEntrada(**lote))
            validar_lote(sesion, guardado)
            segundos = time.perf_counter() - inicio
            detectado = {f.num_factura: {h.regla_codigo for h in f.hallazgos} for f in guardado.facturas}
    finally:
        motor.dispose()

    sembradas = {(f, r) for f, reglas in esperado["reglas_por_factura"].items() for r in reglas}
    halladas = {(f, r) for f, reglas in detectado.items() for r in reglas}
    con_error = set(esperado["reglas_por_factura"])
    correctas = set(detectado) - con_error
    marcadas = sum(1 for f in correctas if detectado[f])

    n, x = len(sembradas), len(sembradas & halladas)
    p = x / n if n else 0.0
    z = (p - P0) / math.sqrt(P0 * (1 - P0) / n) if n else 0.0
    valor_p = valor_p_exacto(n, x)
    rechaza = n > 0 and z > _NORMAL.inv_cdf(1 - ALFA) and valor_p < ALFA

    codigos = sorted({r for _, r in sembradas})
    por_regla = [DeteccionPorRegla(c, sum(1 for _, r in sembradas if r == c),
                                   sum(1 for par in sembradas & halladas if par[1] == c)) for c in codigos]
    if rechaza:
        conclusion = ("Se rechaza H0: con un nivel de significancia de 0,05, la sensibilidad del sistema es mayor "
                      "que el 95 %.")
    else:
        conclusion = ("No se rechaza H0: con estos datos no hay evidencia suficiente de que la sensibilidad "
                      "supere el 95 %.")
    return ResultadoEvaluacion(
        semilla=semilla, facturas=cantidad, facturas_con_error=len(con_error), facturas_correctas=len(correctas),
        sembradas=n, detectadas=x, no_detectadas=len(sembradas - halladas),
        hallazgos_de_mas=len(halladas - sembradas), correctas_marcadas=marcadas, sensibilidad=p,
        tasa_falsas_alarmas=marcadas / len(correctas) if correctas else 0.0,
        limite_inferior=limite_inferior(n, x), z=z, valor_p_exacto=valor_p, rechaza_h0=rechaza,
        segundos=segundos, conclusion=conclusion, por_regla=por_regla,
    )
