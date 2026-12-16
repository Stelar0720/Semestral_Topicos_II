# Arquitectura implementada

```text
Navegador: HTML + CSS + JavaScript estáticos
       ↕ HTTP
FastAPI (API y archivos estáticos)
       ↓
Servicios de negocio deterministas
       ↓
SQLAlchemy → SQLite local
```

`app/main.py` expone API y sirve `app/static/`; `app/services.py` contiene reglas; `app/models.py` y `app/database.py` definen persistencia; `app/seed.py` prepara datos ficticios; `tests/` contiene pruebas. Uvicorn sirve la aplicación. No se usan Jinja2, Bootstrap, Chart.js ni Alembic. Al iniciar se ejecuta `Base.metadata.create_all`, que crea tablas ausentes pero **no migra esquemas existentes**; una estrategia de migraciones futuras queda pendiente.

La evaluación de políticas se ejecuta al iniciar, al cambiar el día mientras el proceso está activo y ante operaciones relevantes; también puede invocarse mediante API. No equivale a un planificador independiente con el servidor apagado. SQLite usa claves foráneas y reserva de escritura en pagos y evaluación. Importes en centavos enteros y fecha local del servidor; zona horaria y adecuación operativa requieren validación. No hay autenticación; uso previsto únicamente como demo local.

Sin dependencias de Odoo, servicios de correo, LLM ni MCP. El workflow está publicado en develop y aprobó pruebas para ee11dec; consultar `../docs/phase4/VALIDACION.md`. Diagramas finales: `../docs/architecture/final-architecture.svg`, `.png` y `.drawio`. El diagrama original enviado al profesor no se localizó; se solicitó a Jack y no se recreó como evidencia histórica.


## Fase 4.3 — catálogo y facturas detalladas

Fase 4.3: el catálogo y las líneas de factura usan la API y persistencia existentes; no se agregan servicios externos ni cambios a la arquitectura de alto nivel. SQLite create_all no migra esquemas anteriores.
