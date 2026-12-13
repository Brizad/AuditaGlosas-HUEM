# Licencias

## Licencia del proyecto

AuditaGlosas HUEM se distribuye con la **licencia MIT** (ver [LICENSE](LICENSE)).
© 2026 Brayan David Amado Ramírez, Yarly Melitza Guerrero Berbesi y Einer Arlex Alvear Jaimes.

## Componentes de terceros

El sistema usa solo componentes de código abierto. Versiones de `backend/requirements.txt`:

| Componente | Versión | Para qué se usa | Licencia |
|---|---|---|---|
| FastAPI | 0.168.0 | Servidor web y API | MIT |
| Starlette (dependencia de FastAPI) | 1.10.0 | Base del servidor web | BSD-3-Clause |
| Pydantic (dependencia de FastAPI) | 2.14.4 | Validación de los datos que llegan | MIT |
| Uvicorn | 0.56.0 | Servidor que ejecuta la aplicación | BSD-3-Clause |
| SQLAlchemy | 2.1.10 | Acceso a la base de datos | MIT |
| pytest | 9.2.0 | Pruebas automáticas | MIT |
| httpx2 | 2.18.1 | Cliente HTTP para las pruebas de la API | BSD-3-Clause |
| psycopg (opcional) | 3.3.10 | Conexión con PostgreSQL | LGPL-3.0 |
| SQLite | 3.x (incluido en Python) | Base de datos de la demo | Dominio público |
| PostgreSQL (opcional) | 14 o superior | Base de datos propuesta para producción | PostgreSQL License |
| Python | 3.12 | Lenguaje del servidor | PSF License |

El frontend está hecho con **HTML, CSS y JavaScript propios**, sin librerías externas. Los íconos son SVG
dibujados en el mismo código.

La documentación interactiva de la API (`/docs`) la genera FastAPI con Swagger UI (Apache-2.0), que se carga
desde internet al abrir esa página.

## Servicios externos

| Servicio | Uso | ¿Es obligatorio? |
|---|---|---|
| Render (plan gratuito) | Publicar la demo en https://auditaglosas-huem.onrender.com | No: el sistema corre en local |
| GitHub y GitHub Actions | Repositorio, tablero y "despertador" que visita la demo cada 5 minutos | No para ejecutar el sistema |

## Datos

Todos los datos de `data/` y `database/` son **sintéticos**. No contienen información personal real (Ley 1581 de 2012).
