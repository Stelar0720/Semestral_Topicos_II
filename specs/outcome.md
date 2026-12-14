# Resultado y alcance

## Confirmado por el director en la solicitud
Prototipo web local e independiente de Odoo, con datos ficticios: dashboard de cuentas por cobrar, clientes, facturas y saldos, condiciones inmediato/15/30/45/60 días, antigüedad, morosidad, pagos, promesas, alertas/recordatorios, restricciones de crédito y políticas configurables. Notificaciones externas se simulan. La segunda fase autoriza avanzar con el desarrollo; el funcionamiento requiere evidencia de implementación y pruebas.

Por decisión de alcance de esta fase, el producto no incorpora asistente de IA, LLM ni integración MCP. La IA y los agentes apoyan el proceso de desarrollo, no constituyen una funcionalidad de la aplicación.

## Propuesta de primera entrega
Una empresa y moneda de demostración; operación local; sin integración externa ni autenticación real para la demostración, sujeto a aprobación. Datos ficticios reiniciables y recorrido reproducible. Reportes PDF, multiempresa, multimoneda, conciliación bancaria, notas de crédito y correo real quedan como decisiones de alcance pendientes, no se declaran descartados definitivamente. La referencia contiene conceptos de estas capacidades que requieren adaptación.

## Pendientes de aprobación
Límites de fechas y redondeo, definición de moroso, umbrales, cumplimiento de promesas parciales, reglas de restricción y levantamiento, roles, moneda y semilla, automatización local y prioridades. Las reglas iniciales son propuestas para validación humana; ver `business-rules.md` y `architecture.md`.
