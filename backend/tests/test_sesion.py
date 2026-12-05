"""Inicio de sesión del equipo: visitantes solo consultan, el equipo hace cambios."""
import pytest

from app.servicios import sesion as servicio

CLAVE = "clave-de-prueba-123"


@pytest.fixture()
def protegido(cliente, monkeypatch):
    """Sistema con contraseña de equipo configurada, como en Render."""
    monkeypatch.setenv("EQUIPO_CLAVE", CLAVE)
    monkeypatch.setenv("EQUIPO_USUARIO", "equipo")
    servicio._fallidos.clear()
    yield cliente
    servicio._fallidos.clear()
    cliente.cookies.clear()


def entrar(cliente, clave=CLAVE, usuario="equipo"):
    return cliente.post("/api/sesion", json={"usuario": usuario, "clave": clave})


def test_sin_contrasena_configurada_todo_sigue_abierto(cliente, monkeypatch):
    monkeypatch.delenv("EQUIPO_CLAVE", raising=False)
    assert cliente.get("/api/sesion").json() == {"protegido": False, "equipo": True}
    assert cliente.post("/api/reglas/FA-01/desactivar").status_code == 200


def test_un_visitante_puede_consultar(protegido):
    assert protegido.get("/api/sesion").json() == {"protegido": True, "equipo": False}
    assert protegido.get("/api/lotes").status_code == 200
    assert protegido.get("/api/lotes/1/resultados").status_code == 200
    assert protegido.get("/").status_code == 200


@pytest.mark.parametrize("metodo, direccion", [
    ("post", "/api/reglas/FA-01/desactivar"),
    ("post", "/api/lotes/1/validar"),
    ("delete", "/api/lotes/1"),
    ("delete", "/api/eps/EPS-ALFA"),
    ("put", "/api/eps/EPS-ALFA"),
])
def test_un_visitante_no_puede_cambiar_nada(protegido, metodo, direccion):
    respuesta = getattr(protegido, metodo)(direccion)
    assert respuesta.status_code == 401
    assert "modo visitante" in respuesta.json()["detail"]
    assert protegido.get("/api/lotes").json()  # el lote demo sigue ahí


def test_un_visitante_si_puede_correr_la_evaluacion(protegido):
    respuesta = protegido.post("/api/evaluacion", json={"cantidad": 100, "porcentaje_error": 30, "semilla": 7})
    assert respuesta.status_code == 200


def test_el_equipo_entra_y_puede_hacer_cambios(protegido):
    respuesta = entrar(protegido)
    assert respuesta.status_code == 200
    cookie = respuesta.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie
    assert protegido.get("/api/sesion").json() == {"protegido": True, "equipo": True}
    assert protegido.post("/api/reglas/FA-01/desactivar").status_code == 200


def test_al_salir_vuelve_a_ser_visitante(protegido):
    entrar(protegido)
    assert protegido.delete("/api/sesion").status_code == 204
    protegido.cookies.clear()
    assert protegido.post("/api/reglas/FA-01/desactivar").status_code == 401


def test_contrasena_equivocada(protegido):
    respuesta = entrar(protegido, clave="otra")
    assert respuesta.status_code == 401
    assert respuesta.json()["detail"] == "Usuario o contraseña incorrectos."
    assert entrar(protegido, usuario="admin").status_code == 401


def test_muchos_intentos_fallidos_se_bloquean(protegido):
    for _ in range(servicio.INTENTOS_MAXIMOS):
        assert entrar(protegido, clave="mala").status_code == 401
    # Ya bloqueado: ni siquiera la contraseña correcta pasa hasta que termine la espera.
    assert entrar(protegido).status_code == 429


def test_una_cookie_falsificada_no_sirve(protegido):
    protegido.cookies.set(servicio.NOMBRE_COOKIE, "equipo|9999999999|firma-inventada")
    assert protegido.post("/api/reglas/FA-01/desactivar").status_code == 401


def test_la_sesion_vence(monkeypatch):
    monkeypatch.setenv("EQUIPO_CLAVE", CLAVE)
    token = servicio.crear_token(ahora=1000)
    assert servicio.token_valido(token, ahora=1000 + 60)
    assert not servicio.token_valido(token, ahora=1000 + servicio.DURACION_SEGUNDOS + 1)


def test_cambiar_la_contrasena_cierra_las_sesiones(monkeypatch):
    monkeypatch.setenv("EQUIPO_CLAVE", CLAVE)
    token = servicio.crear_token()
    monkeypatch.setenv("EQUIPO_CLAVE", "nueva-clave")
    assert not servicio.token_valido(token)
