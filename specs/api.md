# API propuesta

Prefijo sugerido `/api`. JSON; montos en centavos enteros y fechas ISO 8601. Las reglas se ejecutan en servicios del servidor. El producto no incorpora LLM ni MCP. Contrato y manejo de autenticación sujetos a diseño y validación.

| Método y ruta | Propósito | Validaciones o resultado |
|---|---|---|
| GET /dashboard | indicadores y bandas | misma fecha de corte que cartera |
| GET/POST /clients | listar/crear clientes ficticios | condición 0/15/30/45/60 |
| GET /clients/{id} | detalle y cartera | 404 si no existe |
| GET/POST /invoices | listar/crear facturas | cliente, total y fechas válidos |
| GET /invoices/{id} | detalle y saldo calculado | 404 si no existe |
| POST /invoices/{id}/payments | registrar pago | >0, ≤ saldo, referencia única; transacción |
| GET/POST /promises | listar/crear promesas | factura, fechas y monto válidos |
| POST /promises/{id}/cancel | cancelar | transición permitida |
| GET /alerts | listar alertas | filtros por estado y tipo |
| POST /alerts/{id}/resolve | atender/resolver | transición válida |
| GET/POST /reminders | listar/crear recordatorio simulado | nunca envío externo |
| GET/PUT /policy | consultar/actualizar políticas | rangos validados |
| POST /clients/{id}/restrictions | aplicar restricción | acción humana y motivo |
| POST /restrictions/{id}/lift | levantar restricción | acción humana y motivo |
| POST /automation/evaluate | evaluación reproducible local | idempotente; fecha controlada |

Errores propuestos: 404 para recurso inexistente, 422 para entradas inválidas, 409 para conflicto de saldo, duplicado o transición. El detalle de payloads, seguridad, paginación y concurrencia se cerrará al implementar y probar; esta especificación no acredita disponibilidad de endpoints.
