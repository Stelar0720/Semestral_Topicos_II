# Arquitectura propuesta — pendiente de aprobación

La referencia es un módulo Odoo 18: modelos heredados, XML, ORM, OWL, QWeb, servicios de correo y cron; no se trasladan como implementación. Propuesta independiente:

```text
Navegador: HTML/Jinja2 + Bootstrap + JS + Chart.js
        ↓ HTTP
FastAPI (rutas, validación y presentación)
        ↓
Servicios de dominio deterministas (cartera, pagos, políticas, alertas)
        ↓                         ↘
SQLAlchemy → SQLite              adaptadores opcionales de IA/notificaciones
        ↑
Alembic/migraciones; automatización invocable localmente; pytest
```

Python/FastAPI/SQLAlchemy/SQLite: propuesta razonable para una instalación local sencilla; Alembic si se requiere evolución reproducible del esquema; Jinja2 y Bootstrap para interfaz simple; JS y Chart.js solo donde aporten gráficos. Pytest para reglas e integración; GitHub Actions propuesto para CI cuando exista remoto autorizado. Fijar versiones y compatibilidad al implementarse; no se han instalado ni verificado paquetes. Automatización propuesta: comando manual reproducible para demo y eventualmente planificador externo, sin proceso adicional obligatorio.

MCP/LLM: integración opcional y posterior a aprobación, no dependencia de arranque. Si se aprueba, herramientas MCP solo exponen agregados ficticios de lectura; servidor calcula cifras deterministas, sin herramientas de escritura o bloqueo; el LLM explica y cita resultados, no decide cifras ni restricciones. Si no hay proveedor/credenciales, la aplicación base sigue funcionando. Sin datos reales ni secretos en prompts o Git.

Estructura futura sugerida: `app/{ui,api,domain,persistence,integrations,automation}`, `templates/`, `static/`, `migrations/`, `tests/`. No creada como aplicación en esta fase. Para dinero proponer centavos enteros o Decimal cuantizado, nunca flotantes binarios; una única moneda pendiente de aprobación. Persistencia y operaciones de pago transaccionales, con validaciones servidor y prevención de pagos duplicados.
