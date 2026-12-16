# Resultado y alcance

## Cambio aprobado COB-018, fase 4.1
Incorporar restricción automática por saldo vencido acumulado por cliente, además de antigüedad; umbral general inicial USD 10.000 y excepción individual opcional. Las facturas vigentes no participan. Implementación y aceptación personal de Jack deben verificarse antes de cerrar.

**Actualización de fase 4:** se corrigieron la selección contextual de promesas, la semántica pública de fecha y la atribución de pagos; la política inicial nueva levanta el bloqueo automático al bajar de 30 días. Ver `../docs/phase4/VALIDACION.md`. La aceptación de Jack sigue pendiente.

CobraTo es un prototipo local independiente de Odoo con datos ficticios. El código incorpora dashboard, clientes, facturas, pagos, antigüedad, morosidad, promesas, alertas, recordatorios simulados, restricciones de crédito y políticas configurables. Se han ejecutado 23 pruebas automatizadas según el reporte de QA; no se ha realizado validación visual en navegador ni aceptación del director. El funcionamiento de cada flujo queda sujeto a esas limitaciones.

El producto no incorpora asistente de IA, LLM ni integración MCP. La IA y los agentes apoyan el desarrollo. No hay correo externo, integración bancaria, PDF, multimoneda ni multiempresa. Se propone una única empresa y moneda para demostración; la moneda y las políticas requieren validación humana. No usar información real de clientes.


## Fase 4.3 — catálogo y facturas detalladas

Fase 4.3 aprobada por Jack: catálogo de bienes y servicios, facturas detalladas con impuesto simplificado y modalidades de inicio limpio y demo. Se mantienen facturas manuales y reglas de cobro.
