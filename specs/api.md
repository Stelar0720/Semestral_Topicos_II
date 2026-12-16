# API implementada

## Cambio COB-018
`GET/PUT /api/policy` incluye `overdue_threshold_cents` entero positivo. `POST/PUT /api/clients` acepta `overdue_threshold_cents` positivo o `null` para heredar; las respuestas incluyen `effective_threshold_cents`, `overdue_cents` y `restriction_causes`. `GET /api/alerts` expone descripción, saldo, umbral y `invoice_id: null` para alertas de cliente. Cambios de política y cliente desencadenan reevaluación; un levantamiento incompatible devuelve 409. No enviar importes financieros como flotantes.

Rutas en `app/main.py`; JSON con fechas ISO y montos en centavos. El detalle interactivo está disponible localmente en `/docs` cuando se ejecuta FastAPI.

| Método y ruta | Operación |
|---|---|
| GET /api/dashboard | indicadores actuales; `as_of`, si se envía, debe ser la fecha local actual; otra fecha devuelve 422 |
| GET, POST /api/clients | listar y crear clientes |
| GET, PUT /api/clients/{client_id} | detalle con facturas, pagos e historial; actualizar |
| GET, POST /api/invoices | listar y crear facturas |
| GET /api/invoices/{invoice_id} | detalle de factura |
| POST /api/invoices/{invoice_id}/payments | registrar pago |
| GET, POST /api/promises | listar y crear promesas |
| GET, POST /api/reminders | listar y registrar recordatorios |
| POST /api/reminders/{reminder_id}/simulate | simular notificación |
| GET /api/reminders/{reminder_id}/history | consultar historial |
| GET /api/alerts | listar alertas |
| GET, PUT /api/policy | consultar o cambiar política |
| POST /api/evaluate | evaluar con fecha actual del servidor |
| POST /api/clients/{client_id}/restriction | restringir manualmente con motivo |
| POST /api/clients/{client_id}/lift | levantar con motivo si la política lo permite |

Validaciones devuelven 422, ausencia 404 y diversos conflictos 409. No hay rutas para cancelar promesas ni resolver alertas manualmente. No hay autenticación ni endpoints IA/MCP; el prototipo está destinado a uso local. La publicación de esta lista no equivale a probar cada ruta individualmente.


## Fase 4.3 — catálogo y facturas detalladas

Fase 4.3 incorpora operaciones de catálogo y creación/consulta de facturas detalladas; la validación y cálculo de importes se efectúa en servidor. Consultar OpenAPI local para contrato exacto.

Contrato fase 4.3: `GET/POST /api/products`, `GET/PUT /api/products/{id}`; `name`, `reference`, `kind` (`good`/`service`), `cost_cents`, `price_cents`, `description`, `active`. Las facturas detalladas reciben líneas `product_id`, `description`, `quantity` entera y `unit_price_cents`, con `tax_rate` 0 o 7.
