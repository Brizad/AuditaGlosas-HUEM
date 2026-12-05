"""Endpoint de la evaluación de la capacidad de detección (OE5)."""
from dataclasses import asdict

from fastapi import APIRouter

from app.respuestas import EvaluacionEntrada, EvaluacionSalida
from app.servicios.evaluacion import evaluar_deteccion

enrutador = APIRouter(prefix="/api/evaluacion", tags=["Evaluación"])


@enrutador.post("", response_model=EvaluacionSalida, summary="Evaluar la capacidad de detección")
def evaluar(entrada: EvaluacionEntrada):
    """Genera un lote sintético con errores conocidos, lo valida y compara lo detectado con lo sembrado.

    Corre en una base de datos aparte, en memoria: no modifica los lotes ni el catálogo del sistema.
    """
    return asdict(evaluar_deteccion(entrada.cantidad, entrada.porcentaje_error, entrada.semilla))
