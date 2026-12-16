# CobraTo — gestión local de cobros

Prototipo académico de Jack García (1GS241), Universidad Tecnológica de Panamá, Tópicos Especiales II, profesor Regis Rivera. Gestiona clientes, facturas, pagos, promesas, recordatorios simulados, alertas, políticas y restricciones con datos ficticios. Es independiente de Odoo y de servicios externos; no incluye IA en el producto.

## Requisitos e instalación

Python 3.14 y pip (instalación limpia verificada en Windows con Python 3.14.3). Node.js es opcional para una prueba de interfaz: si falta, pytest la omite. El archivo fijado no incluye hashes; para otras plataformas o versiones de Python se debe verificar compatibilidad. En PowerShell, desde esta carpeta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Abrir http://127.0.0.1:8000. En macOS/Linux utilizar `.venv/bin/python` en lugar de `.venv\Scripts\python.exe`. **Inicio limpio:** con una ruta de base nueva, el servidor crea la estructura y políticas sin registros comerciales. Para una demo, detenga el servidor e inicialice en una ruta nueva con `.\.venv\Scripts\python.exe -m app.seed` antes del primer arranque; para restaurar una demo marcada existente consulte la sección siguiente. El inicializador no sustituye automáticamente bases existentes. El servidor usa por defecto `demo.db` en esta carpeta, ignorada por Git. Para otra base SQLite, configurar `DATABASE_URL`; el inicializador nunca la modifica.

## Restaurar la demostración

**Compatibilidad de fase 4.1:** `create_all` no modifica esquemas existentes. Si el servidor informa que la base tiene un esquema anterior, deténgalo y haga una copia de seguridad antes de actuar. Solo si `demo.db` es una demo ficticia marcada y acepta perder sus cambios, ejecute el comando de restauración indicado abajo; nunca aplique la restauración a información necesaria. Para bases no marcadas, no hay migración automática: conserve los datos y defina un procedimiento de migración con aprobación de Jack.

Detener primero el servidor y ejecutar:

```powershell
.\.venv\Scripts\python.exe -m app.seed --reset
```

Se restauran solo los datos ficticios de `demo.db` con marcador válido; se rechazan bases sin marca y enlaces simbólicos. La restauración elimina las modificaciones hechas a esa demo. No usar información real. Las fechas de la semilla son relativas al día actual. El arranque limpio crea también el marcador de demo; no ejecute --reset sin respaldar primero los datos que desee conservar. El comando seed solo actúa sobre demo.db, no sobre una ruta personalizada en DATABASE_URL.

## Pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest tests -q
```

La suite usa una base temporal aislada. El workflow de la fase 4 usa dependencias fijadas; GitHub Actions ejecutó 38 pruebas correctamente en `develop` para `ee11dec`. La especificación OpenAPI local está en http://127.0.0.1:8000/docs. [Recorrido y matriz académica](docs/demo-script.md); [validación fase 4](docs/phase4/VALIDACION.md); [aceptación de Jack](docs/human-acceptance.md); [evidencia GitHub](docs/github-evidence.md).

## Alcance y precauciones

La política COB-018 restringe automáticamente por antigüedad o por saldo vencido acumulado: umbral general inicial $10.000, configurable, con excepción individual opcional. El detalle del cliente muestra saldo, umbral efectivo y motivos. Horizonte Ficticio es el escenario propuesto para demostrar bloqueo exclusivamente por monto. Las notificaciones son simuladas.

Un usuario local, una moneda (USD), sin autenticación ni seguridad para exponerlo en red. No usar para operaciones reales ni información sensible. El bloqueo inicial es a los 30 días y el levantamiento automático hasta 29; bases existentes conservan su configuración y deben ajustarse desde Configuración o restaurarse conscientemente. Las restricciones manuales requieren levantamiento explícito y cumplen la política. Las notificaciones solo se simulan. El dashboard público solo acepta la fecha actual, no reconstruye saldos históricos. La base usa creación inicial de tablas con SQLAlchemy, sin migraciones Alembic: cambios futuros de esquema requieren una estrategia de migración. Jack comunicó haber probado la aplicación y autorizó el cierre; esto no implica validación de todos los dispositivos.

## Git

Repositorio público: https://github.com/Stelar0720/Semestral_Topicos_II. El [Project](https://github.com/users/Stelar0720/projects/5) organiza issues creados después del desarrollo inicial. Consultar PROJECT_STATUS.md para el estado vigente de `main` y `develop`; `feature/*` y `fix/*` identifican trabajo por historia. El [PR #17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) documenta la integración; consultar su estado vigente en GitHub. Las revisiones locales y contribuciones reales se registran en `docs/review.md` y `docs/ai-log.md`; los mensajes de commit describen roles y no sustituyen la identidad Git real.

## Catálogo y facturas detalladas — fase 4.3

Productos permite registrar bienes y servicios en USD, archivarlos y reactivarlos. Las facturas manuales siguen aceptando un monto final; las facturas detalladas conservan sus líneas históricas y calculan ITBMS simplificado de 0% o 7%. Las cantidades son enteras. La API y OpenAPI locales detallan los campos; no es facturación fiscal.

## Facturas — revisión 4.4.1
Facturas presenta un listado con búsqueda y estado. Nuevo abre una página independiente para registrar líneas de productos; las facturas históricas manuales siguen siendo consultables. El documento registrado permite consultar pagos y registrar un pago pendiente. Descartar advierte cuando hay cambios sin guardar. La API conserva compatibilidad con la modalidad manual.

## Problema, resultado y arquitectura

El proyecto aborda el seguimiento manual de cuentas pendientes mediante una cartera local con vencimientos, alertas y restricciones deterministas. El resultado esperado y su alcance se describen en [outcome](specs/outcome.md). La interfaz HTML, CSS y JavaScript se comunica con FastAPI/Uvicorn; los servicios aplican reglas y SQLAlchemy persiste en SQLite. Consulte la [arquitectura](specs/architecture.md), el [modelo de datos](specs/data-model.md) y el [diagrama final](docs/architecture/final-architecture.svg).

El desarrollo combinó dirección humana, agentes especializados y pruebas; sus contribuciones reales y decisiones constan en [AI Development Log](docs/ai-log.md). La IA se utilizó durante el desarrollo, no como componente del producto. El [estado maestro](PROJECT_STATUS.md), [evidencia GitHub](docs/github-evidence.md) y [matriz académica](docs/FINAL_COMPLIANCE.md) distinguen hechos comprobados de pendientes.
