# CobraTo — gestión local de cobros

Prototipo académico de Jack García (1GS241), Universidad Tecnológica de Panamá, Tópicos Especiales II, profesor Regis Rivera. Gestiona clientes, facturas, pagos, promesas, recordatorios simulados, alertas, políticas y restricciones con datos ficticios. Es independiente de Odoo y de servicios externos; no incluye IA en el producto.

## Requisitos e instalación

Python 3.13 o 3.14 y pip. En PowerShell, desde esta carpeta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m app.seed
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Abrir http://127.0.0.1:8000. En macOS/Linux utilizar `.venv/bin/python` en lugar de `.venv\Scripts\python.exe`. **Inicialice la demo antes de iniciar el servidor:** la aplicación crea tablas al arrancar y el inicializador se niega a modificar una base sin marca de demostración. El servidor usa por defecto `demo.db` en esta carpeta, ignorada por Git. Para otra base SQLite, configurar `DATABASE_URL`; el inicializador nunca la modifica.

## Restaurar la demostración

Detener primero el servidor y ejecutar:

```powershell
.\.venv\Scripts\python.exe -m app.seed --reset
```

Se restauran solo los datos ficticios de `demo.db` con marcador válido; se rechazan bases sin marca y enlaces simbólicos. La restauración elimina las modificaciones hechas a esa demo. No usar información real. Las fechas de la semilla son relativas al día actual. Si la aplicación se inició antes de la semilla y creó una base sin marcador, no se restaurará automáticamente; inspeccionar esa base y resolverla manualmente, sin borrar datos que se necesiten.

## Pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

La suite usa una base temporal aislada. El workflow está publicado en `develop`; GitHub Actions aún no presenta ejecuciones. La especificación OpenAPI local está en http://127.0.0.1:8000/docs. [Recorrido y matriz académica](docs/demo-script.md); [revisión](docs/review.md); [registro IA](docs/ai-log.md); [evidencia GitHub](docs/github-evidence.md).

## Alcance y precauciones

Un usuario local, una moneda (USD), sin autenticación ni seguridad para exponerlo en red. No usar para operaciones reales ni información sensible. Las políticas de bloqueo y levantamiento se evalúan determinísticamente al iniciar, al cambiar el día y al registrar operaciones; las restricciones manuales requieren levantamiento explícito y cumplen la política. Las notificaciones solo se simulan. La base usa creación inicial de tablas con SQLAlchemy, sin migraciones Alembic: cambios futuros de esquema requieren una estrategia de migración. La validación visual en navegador queda pendiente por indisponibilidad del entorno de navegador.

## Git

Repositorio público: https://github.com/Stelar0720/Semestral_Topicos_II. El [Project](https://github.com/users/Stelar0720/projects/5) organiza issues creados después del desarrollo inicial. `main` conserva la base estable inicial; `develop` integra cambios revisados; `feature/*` y `fix/*` identifican trabajo por historia. El [PR borrador #17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) propone integrar develop en main y no ha sido fusionado. Las revisiones locales y contribuciones reales se registran en `docs/review.md` y `docs/ai-log.md`; los mensajes de commit describen roles y no sustituyen la identidad Git real.
