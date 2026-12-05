"""Evaluación de la capacidad de detección (OE5): servicio, estadística y API."""
import math

import pytest

from app.servicios.evaluacion import evaluar_deteccion, limite_inferior, valor_p_exacto


def test_valor_p_exacto_coincide_con_el_calculo_a_mano():
    # Detectar 10 de 10 si la sensibilidad fuera 0,95: 0,95^10.
    assert valor_p_exacto(10, 10) == pytest.approx(0.95 ** 10)
    # Detectar 9 o más de 10: 0,95^10 + 10 × 0,95^9 × 0,05.
    assert valor_p_exacto(10, 9) == pytest.approx(0.95 ** 10 + 10 * 0.95 ** 9 * 0.05)
    assert valor_p_exacto(10, 0) == pytest.approx(1.0)


def test_limite_inferior_cuando_no_hay_fallos():
    assert limite_inferior(347, 347) == pytest.approx(0.05 ** (1 / 347))
    assert 0 < limite_inferior(100, 90) < 0.9


def test_la_evaluacion_detecta_todo_lo_sembrado_sin_falsas_alarmas():
    r = evaluar_deteccion(cantidad=200, porcentaje_error=30, semilla=7)
    assert r.facturas == 200 and r.facturas_con_error + r.facturas_correctas == 200
    assert r.sembradas > 0 and r.detectadas == r.sembradas and r.no_detectadas == 0
    assert r.correctas_marcadas == 0 and r.hallazgos_de_mas == 0
    assert r.sensibilidad == 1.0
    assert sum(fila.sembradas for fila in r.por_regla) == r.sembradas


def test_resultado_del_informe_con_la_semilla_2026():
    """La Tabla 23 del trabajo de grado: 347 de 347, z = 4,27."""
    r = evaluar_deteccion(cantidad=1000, porcentaje_error=30, semilla=2026)
    assert (r.sembradas, r.detectadas, r.correctas_marcadas) == (347, 347, 0)
    assert r.z == pytest.approx(4.27, abs=0.01) and r.rechaza_h0
    assert math.isclose(r.valor_p_exacto, 0.95 ** 347, rel_tol=1e-9)


def test_la_evaluacion_no_toca_la_base_del_sistema(cliente):
    antes = cliente.get("/api/lotes").json()
    assert cliente.post("/api/evaluacion", json={"cantidad": 100, "semilla": 3}).status_code == 200
    assert cliente.get("/api/lotes").json() == antes


def test_api_de_evaluacion(cliente):
    respuesta = cliente.post("/api/evaluacion", json={"cantidad": 300, "porcentaje_error": 20, "semilla": 11})
    assert respuesta.status_code == 200, respuesta.text
    datos = respuesta.json()
    assert datos["detectadas"] == datos["sembradas"] and datos["rechaza_h0"] in (True, False)
    assert {fila["codigo"] for fila in datos["por_regla"]} <= {"FA-01", "FA-02", "FA-03", "FA-04", "TA-01", "TA-02", "SO-01", "AU-01"}
    assert "H0" in datos["conclusion"]


@pytest.mark.parametrize("cuerpo", [{"cantidad": 50}, {"cantidad": 5000}, {"porcentaje_error": 90}, {"semilla": -1}])
def test_api_de_evaluacion_rechaza_valores_fuera_de_rango(cliente, cuerpo):
    assert cliente.post("/api/evaluacion", json=cuerpo).status_code == 422
