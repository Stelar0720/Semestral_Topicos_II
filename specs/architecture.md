# Arquitectura de la segunda fase — diseño propuesto

La referencia es un módulo Odoo 18: modelos heredados, XML, ORM, OWL, QWeb, servicios de correo y cron; no se trasladan como implementación. Propuesta independiente:

```text
Navegador: HTML/Jinja2 + Bootstrap + JS + Chart.js
        ↓ HTTP
FastAPI (rutas, validación y presentación)
        ↓
Servicios de dominio deterministas (cartera, pagos, políticas, alertas)
        ↓                         ↘
SQLAlchemy → SQLite              notificaciones simuladas
        ↑
Alembic/migraciones; automatización invocable localmente; pytest
```

Python/FastAPI/SQLAlchemy/SQLite: propuesta razonable para una instalación local sencilla; Alembic si se requiere evolución reproducible del esquema; Jinja2 y Bootstrap para interfaz simple; JS y Chart.js solo donde aporten gráficos. Pytest para reglas e integración; GitHub Actions propuesto para CI cuando exista remoto autorizado. Fijar versiones y compatibilidad al implementarse; no se han instalado ni verificado paquetes. Automatización propuesta: comando manual reproducible para demo y eventualmente planificador externo, sin proceso adicional obligatorio.

El producto no incorpora asistente de IA, LLM ni MCP. La IA apoya el desarrollo y se documenta en el registro del proyecto; no participa en cálculos o decisiones de la aplicación.

Estructura sugerida: `app/{ui,api,domain,persistence,automation}`, `templates/`, `static/`, `migrations/` si se adopta Alembic y `tests/`. Dinero en centavos enteros; una única moneda es propuesta para la demostración. Persistencia y operaciones de pago transaccionales, con validaciones servidor y prevención de pagos duplicados. Uvicorn sirve la aplicación local. Bootstrap y Chart.js deben funcionar sin conexión si se utilizan.
