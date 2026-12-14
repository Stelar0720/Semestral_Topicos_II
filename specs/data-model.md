# Modelo de datos propuesto

| Entidad | Campos principales | Relaciones y restricciones propuestas |
|---|---|---|
| Cliente | id, nombre ficticio, contacto ficticio, condición de días, estado | 1:N facturas, promesas y restricciones |
| Factura | id, cliente_id, número único, emisión, condición aplicada, vencimiento, total_centavos, estado | 1:N pagos y alertas; total positivo; condición y vencimiento congelados |
| Pago | id, factura_id, fecha, importe_centavos, referencia ficticia única | N:1 factura; > 0 y ≤ saldo en transacción |
| Promesa | id, factura_id, fecha_creación, vencimiento, importe_centavos, estado | N:1 factura; fechas válidas; seguimiento de pagos atribuibles pendiente de diseño |
| Alerta | id, cliente_id, factura_id opcional, tipo, severidad, estado, fecha | duplicación de activas impedida incluso con factura nula |
| Recordatorio | id, cliente_id, factura_id opcional, fecha, estado, contenido simulado | referencia a cliente/factura; sin envío real |
| Política | id, días preventivos, días críticos, umbral y parámetros de crédito | configuración validada y versionable |
| Restricción | id, cliente_id, motivo, estado, fechas, responsable | historial de aplicación y levantamiento |

Saldo y antigüedad son resultados derivados de pagos y fecha de corte; no mantener duplicados inconsistentes. Una moneda/empresa es una simplificación propuesta, no decisión aprobada. Facturas/pagos de la referencia viven en contabilidad Odoo; no se copian sus tablas. Este diseño no evidencia implementación ni pruebas.
