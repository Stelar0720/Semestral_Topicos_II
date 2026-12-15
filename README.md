# CobraTo — gestión local de cobros

Prototipo académico de Jack García (1GS241), Universidad Tecnológica de Panamá, Tópicos Especiales II, profesor Regis Rivera. Gestiona clientes, facturas, pagos, promesas, recordatorios simulados, alertas, políticas y restricciones con datos ficticios. Es independiente de Odoo y de servicios externos; no incluye IA en el producto.

## Requisitos e instalación

Python 3.14 y pip (instalación limpia verificada en Windows con Python 3.14.3). Node.js es opcional para una prueba de interfaz: si falta, pytest la omite. El archivo fijado no incluye hashes; para otras plataformas o versiones de Python se debe verificar compatibilidad. En PowerShell, desde esta carpeta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m app.seed
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Abrir http://127.0.0.1:8000. En macOS/Linux utilizar `.venv/bin/python` en lugar de `.venv\Scripts\python.exe`. **Inicialice la demo antes de iniciar el servidor:** la aplicación crea tablas al arrancar y el inicializador se niega a modificar una base sin marca de demostración. El servidor usa por defecto `demo.db` en esta carpeta, ignorada por Git. Para otra base SQLite, configurar `DATABASE_URL`; el inicializador nunca la modifica.

## Restaurar la demostración

**Compatibilidad de fase 4.1:** `create_all` no modifica esquemas existentes. Si el servidor informa que la base tiene un esquema anterior, deténgalo y haga una copia de seguridad antes de actuar. Solo si `demo.db` es una demo ficticia marcada y acepta perder sus cambios, ejecute el comando de restauración indicado abajo; nunca aplique la restauración a información necesaria. Para bases no marcadas, no hay migración automática: conserve los datos y defina un procedimiento de migración con aprobación de Jack.

Detener primero el servidor y ejecutar:

```powershell
.\.venv\Scripts\python.exe -m app.seed --reset
```

Se restauran solo los datos ficticios de `demo.db` con marcador válido; se rechazan bases sin marca y enlaces simbólicos. La restauración elimina las modificaciones hechas a esa demo. No usar información real. Las fechas de la semilla son relativas al día actual. Si la aplicación se inició antes de la semilla y creó una base sin marcador, no se restaurará automáticamente; inspeccionar esa base y resolverla manualmente, sin borrar datos que se necesiten.

## Pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

La suite usa una base temporal aislada. El workflow de la fase 4 usa dependencias fijadas; GitHub Actions ejecutó 38 pruebas correctamente en `develop` para `ee11dec`. La especificación OpenAPI local está en http://127.0.0.1:8000/docs. [Recorrido y matriz académica](docs/demo-script.md); [validación fase 4](docs/phase4/VALIDACION.md); [aceptación de Jack](docs/human-acceptance.md); [evidencia GitHub](docs/github-evidence.md).

## Alcance y precauciones

La política COB-018 restringe automáticamente por antigüedad o por saldo vencido acumulado: umbral general inicial $10.000, configurable, con excepción individual opcional. El detalle del cliente muestra saldo, umbral efectivo y motivos. Horizonte Ficticio es el escenario propuesto para demostrar bloqueo exclusivamente por monto. Las notificaciones son simuladas.

Un usuario local, una moneda (USD), sin autenticación ni seguridad para exponerlo en red. No usar para operaciones reales ni información sensible. El bloqueo inicial es a los 30 días y el levantamiento automático hasta 29; bases existentes conservan su configuración y deben ajustarse desde Configuración o restaurarse conscientemente. Las restricciones manuales requieren levantamiento explícito y cumplen la política. Las notificaciones solo se simulan. El dashboard público solo acepta la fecha actual, no reconstruye saldos históricos. La base usa creación inicial de tablas con SQLAlchemy, sin migraciones Alembic: cambios futuros de esquema requieren una estrategia de migración. La validación visual en navegador queda pendiente de confirmación.

## Git

Repositorio público: https://github.com/Stelar0720/Semestral_Topicos_II. El [Project](https://github.com/users/Stelar0720/projects/5) organiza issues creados después del desarrollo inicial. `main` conserva la base estable inicial; `develop` integra cambios revisados; `feature/*` y `fix/*` identifican trabajo por historia. El [PR borrador #17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) propone integrar develop en main y no ha sido fusionado. Las revisiones locales y contribuciones reales se registran en `docs/review.md` y `docs/ai-log.md`; los mensajes de commit describen roles y no sustituyen la identidad Git real.
