# Reglas de negocio

## Recuperadas del código de referencia, no aprobadas automáticamente
- `../cobros/models/account_move.py`: días de atraso `max(hoy - vencimiento, 0)`; saldo pendiente proviene de residual contable de Odoo.
- `account_statement.py` y dashboard clasifican vigente, 1–7, 8–15, 16–30, 31–60 y más de 60 días; el vencimiento de hoy no está vencido. No asumir que otras vistas/reportes usan las mismas bandas sin verificar.
- `collection_alert.py`: alerta por vencimiento a partir de 30 días y crítica a partir de 60 por defecto; preventiva hasta 7 días antes, excluyendo hoy; deduplicación de alertas activas. Hay además alertas por ausencia de gestión, saldo alto y promesa incumplida. `data/cron.xml` registra un cron diario maestro.
- `payment_promise.py`: vencimiento de la promesa no anterior a su fecha; acciones manuales cumplida/incumplida/cancelada. El cron marca incumplida una promesa pendiente vencida salvo factura pagada/en pago; esta excepción no la marca cumplida automáticamente, y una promesa sin factura puede quedar incumplida. No extrapolar al nuevo diseño sin aprobación.

## Propuestas a aprobar
1. Fecha de vencimiento = fecha de emisión + 0, 15, 30, 45 o 60 días calendario; inmediato = 0; fecha explícita se congela en factura. Atraso solo si fecha de corte > vencimiento y saldo > 0.
2. Saldo = importe original menos pagos aplicados; registrar montos positivos, en centavos, no superiores al saldo, en una transacción. Sin notas de crédito en primera versión propuesta; no borrar pagos sin auditoría.
3. Moroso = cliente con al menos una factura vencida con saldo positivo; crítico desde umbral configurable. Las bandas son mutuamente excluyentes y suman el saldo pendiente.
4. Promesa ligada a factura; cumplida si pagos atribuibles desde la creación alcanzan el monto prometido hasta su vencimiento; incumplida después de esa fecha si no se cumplió. Decidir pagos anteriores, parciales y promesas múltiples antes de implementar.
5. Alertas idempotentes por entidad y tipo mientras estén activas; una corrida repetida no duplica. Recordatorios simulados registran fecha, contenido y estado sin envío externo.
6. Restricción sugerida ante umbral configurado; aplicación y levantamiento requieren acción humana explícita registrada, según reglas deterministas; no se aplica automáticamente por IA. Decidir alcance de bloqueo y excepciones.
7. Políticas incluyen días preventivos, umbral de mora y crítico, reglas de restricción; validar rangos y registrar cambios. Definir zona horaria y fecha de corte.

Riesgos de referencia: SQL de alertas tiene unicidad que no distingue estado; su chequeo maneja facturas nulas por aplicación. Dashboard agrupa importes de distintas monedas y saldo alto también puede sumar sin conversión; estado de cuenta puede restar notas de crédito además del residual y requiere verificar conciliación. No reutilizar esas fórmulas sin validación.
