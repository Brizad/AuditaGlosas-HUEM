"""Inicio de sesión del equipo (dos modos: visitante y equipo).

- Visitante: cualquiera que abra la página. Puede consultar todo y correr la
  evaluación, pero no puede cargar, validar, borrar ni cambiar la configuración.
- Equipo: entra con usuario y contraseña y puede hacer cambios.

La contraseña NO está en el código: se lee de la variable de entorno
`EQUIPO_CLAVE` (en Render se escribe en «Environment»). Si la variable no
existe, el sistema funciona sin protección, como en desarrollo y en las pruebas.

La sesión es una cookie firmada con HMAC-SHA256: guarda el usuario y la hora de
vencimiento, y la firma impide falsificarla. Si se cambia la contraseña, todas
las sesiones abiertas dejan de valer.
"""
import base64
import hashlib
import hmac
import os
import time

NOMBRE_COOKIE = "sesion_equipo"
DURACION_SEGUNDOS = 8 * 60 * 60          # una jornada de trabajo
INTENTOS_MAXIMOS = 5                      # intentos fallidos permitidos...
VENTANA_INTENTOS = 10 * 60               # ...en esta ventana de tiempo, por dirección IP

_fallidos: dict[str, list[float]] = {}


def usuario_equipo() -> str:
    return os.getenv("EQUIPO_USUARIO", "equipo").strip() or "equipo"


def clave_equipo() -> str:
    return os.getenv("EQUIPO_CLAVE", "")


def esta_protegido() -> bool:
    """El sistema exige sesión para hacer cambios solo si hay una contraseña configurada."""
    return bool(clave_equipo())


def _llave() -> bytes:
    # La llave depende de la contraseña: cambiarla invalida las sesiones abiertas.
    secreto = os.getenv("SESION_SECRETO", "") + "|" + clave_equipo()
    return hashlib.sha256(("auditaglosas-sesion|" + secreto).encode()).digest()


def _firmar(texto: str) -> str:
    return base64.urlsafe_b64encode(hmac.new(_llave(), texto.encode(), hashlib.sha256).digest()).decode().rstrip("=")


def credenciales_validas(usuario: str, clave: str) -> bool:
    """Compara en tiempo constante, para no dar pistas por lo que tarda la respuesta."""
    if not esta_protegido():
        return False
    usuario_ok = hmac.compare_digest(usuario.strip().encode(), usuario_equipo().encode())
    clave_ok = hmac.compare_digest(clave.encode(), clave_equipo().encode())
    return usuario_ok and clave_ok


def crear_token(ahora: float | None = None) -> str:
    vence = int((ahora or time.time()) + DURACION_SEGUNDOS)
    contenido = f"{usuario_equipo()}|{vence}"
    return f"{contenido}|{_firmar(contenido)}"


def token_valido(token: str | None, ahora: float | None = None) -> bool:
    if not token or not esta_protegido():
        return False
    partes = token.rsplit("|", 1)
    if len(partes) != 2:
        return False
    contenido, firma = partes
    if not hmac.compare_digest(firma, _firmar(contenido)):
        return False
    try:
        usuario, vence = contenido.split("|")
        return usuario == usuario_equipo() and int(vence) > (ahora or time.time())
    except ValueError:
        return False


def demasiados_intentos(ip: str, ahora: float | None = None) -> bool:
    ahora = ahora or time.time()
    recientes = [t for t in _fallidos.get(ip, []) if ahora - t < VENTANA_INTENTOS]
    _fallidos[ip] = recientes
    return len(recientes) >= INTENTOS_MAXIMOS


def registrar_fallo(ip: str, ahora: float | None = None) -> None:
    _fallidos.setdefault(ip, []).append(ahora or time.time())


def olvidar_fallos(ip: str) -> None:
    _fallidos.pop(ip, None)
