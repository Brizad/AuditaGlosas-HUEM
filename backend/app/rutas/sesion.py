"""Endpoints para entrar y salir como equipo."""
from fastapi import APIRouter, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.servicios import sesion as servicio

enrutador = APIRouter(prefix="/api/sesion", tags=["Sesión"])


class Credenciales(BaseModel):
    usuario: str = Field(min_length=1, max_length=60)
    clave: str = Field(min_length=1, max_length=200)


def ip_de(peticion: Request) -> str:
    """Dirección del visitante (detrás del proxy de Render viene en X-Forwarded-For)."""
    reenviada = peticion.headers.get("x-forwarded-for", "")
    if reenviada:
        return reenviada.split(",")[0].strip()
    return peticion.client.host if peticion.client else "desconocida"


def es_equipo(peticion: Request) -> bool:
    return servicio.token_valido(peticion.cookies.get(servicio.NOMBRE_COOKIE))


def _usa_https(peticion: Request) -> bool:
    return peticion.url.scheme == "https" or peticion.headers.get("x-forwarded-proto", "") == "https"


@enrutador.get("", summary="Estado de la sesión")
def estado(peticion: Request):
    """Dice si el sistema exige sesión para hacer cambios y si quien pregunta ya entró."""
    protegido = servicio.esta_protegido()
    return {"protegido": protegido, "equipo": (not protegido) or es_equipo(peticion)}


@enrutador.post("", summary="Entrar como equipo", responses={401: {"description": "Usuario o contraseña incorrectos."}})
def entrar(datos: Credenciales, peticion: Request):
    if not servicio.esta_protegido():
        return {"protegido": False, "equipo": True}
    ip = ip_de(peticion)
    if servicio.demasiados_intentos(ip):
        return JSONResponse(status_code=429, content={"detail": "Demasiados intentos fallidos. Espere unos minutos e intente de nuevo."})
    if not servicio.credenciales_validas(datos.usuario, datos.clave):
        servicio.registrar_fallo(ip)
        return JSONResponse(status_code=401, content={"detail": "Usuario o contraseña incorrectos."})
    servicio.olvidar_fallos(ip)
    respuesta = JSONResponse(content={"protegido": True, "equipo": True})
    respuesta.set_cookie(
        servicio.NOMBRE_COOKIE, servicio.crear_token(), max_age=servicio.DURACION_SEGUNDOS,
        httponly=True, samesite="strict", secure=_usa_https(peticion), path="/",
    )
    return respuesta


@enrutador.delete("", status_code=204, summary="Salir")
def salir():
    respuesta = Response(status_code=204)
    respuesta.delete_cookie(servicio.NOMBRE_COOKIE, path="/")
    return respuesta
