# Modelo de datos implementado

## Extensión COB-018
`Client.overdue_threshold_cents` es una excepción positiva opcional; `Policy.overdue_threshold_cents` representa el umbral general. Cliente guarda estado manual y causas automáticas; `Alert.invoice_id` admite nulo para alertas agregadas, con descripción, saldo y umbral en centavos. La unicidad por cliente/tipo para alertas sin factura requiere índice parcial: SQLite trata NULL como distinto en restricciones únicas normales. `create_all` no actualiza esquemas; ver README para procedimiento seguro.

`app/models.py` define estas tablas SQLite mediante SQLAlchemy. Todos los datos para la demostración deben ser ficticios.

| Tabla | Campos y relaciones principales |
|---|---|
| clients | nombre, correo, teléfono, condición de pago, indicador restricted; 1:N invoices |
| invoices | cliente, número único, emisión, vencimiento y total en centavos; 1:N payments |
| payments | factura, importe positivo, fecha, referencia única |
| promises | cliente, factura opcional, creación, vencimiento, monto, monto pagado atribuido y estado |
| reminders / reminder_events | cliente, factura opcional, fecha, nota y estado; historial de simulación |
| alerts | cliente, factura opcional, tipo, severidad, estado y fecha; unicidad por factura/tipo o por cliente/tipo para alertas agregadas |
| restriction_events | cliente, fecha, acción y motivo; historial de restricciones |
| policy | tolerancia, umbrales crítico, bloqueo y levantamiento, días preventivos |

El vencimiento de la factura queda almacenado, pero no se conserva un campo independiente con la condición aplicada. Saldo y antigüedad se derivan. Los estados e indicadores se calculan según el código; `create_all` no actualiza bases previas. La moneda es USD; el esquema de migración futuro está pendiente.


## Fase 4.3 — catálogo y facturas detalladas

Fase 4.3: Product representa catálogo, estado y precios en centavos; InvoiceLine conserva referencia, descripción, cantidad, precio y total históricos. Invoice conserva subtotal, impuesto y total para facturas detalladas; facturas manuales existentes permanecen válidas.
