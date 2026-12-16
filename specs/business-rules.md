# Reglas de negocio implementadas

## Cambio COB-018
- Se restringe por antigüedad **o** cuando el saldo vencido acumulado, calculado con la misma tolerancia y residuales del dashboard, alcanza el umbral efectivo. General inicial: 1.000.000 centavos; un umbral individual positivo opcional lo sustituye.
- Una alerta de cliente registra saldo, umbral, fecha y estado; se resuelve al bajar del umbral y se reactiva sin duplicar. La factura es opcional solo para alerta de cliente.
- Levantamiento automático exige que desaparezcan ambas causas y se cumpla `lift_days`; la restricción manual requiere intervención explícita y no puede levantarse mientras subsista una causa automática. Los motivos cambian con historial sin eventos repetidos innecesarios.

El código de `app/services.py` y `app/main.py` es la referencia de esta versión. Jack autorizó en fase 4 las políticas iniciales para la demostración; su aceptación visual y cualquier decisión adicional siguen pendientes. No son una política empresarial de producción.

- La fecha de vencimiento se calcula al crear factura: emisión más 0, 15, 30, 45 o 60 días calendario, según la condición del cliente. Cambios posteriores del cliente no modifican el vencimiento almacenado.
- Saldo = total en centavos menos pagos. Se rechazan pagos no positivos, superiores al saldo, con referencia duplicada, anteriores a emisión o futuros. El pago se registra con transacción y bloqueo de escritura SQLite.
- Atraso = máximo entre cero y días desde vencimiento, si hay saldo. Hoy pertenece a vigente. Bandas: vigente, 1–7, 8–15, 16–30, 31–60 y más de 60. Para morosidad se exige que el atraso supere los días de tolerancia configurados; una factura puede figurar vencida en su estado antes de superar esa tolerancia.
- La política inicial de una base nueva establece tolerancia 0, crítico 60, bloqueo 30, levantamiento 29 y preventivo 7 días. El levantamiento a 29 expresa que ya no se cumple el bloqueo a 30. Se valida que el umbral de levantamiento sea menor que el de bloqueo. Las políticas existentes se conservan; para aplicar estos valores, ajustar Configuración o restaurar conscientemente la demo marcada.
- Se generan alertas por mora después de tolerancia y por vencimiento próximo dentro del intervalo preventivo, incluido el día de vencimiento; se reutiliza una alerta por factura/tipo y se resuelve cuando deja de aplicar. La severidad crítica depende del umbral de días críticos.
- Una restricción automática se aplica al alcanzar el umbral de bloqueo y se levanta al bajar al umbral configurado; ambos eventos quedan registrados. Una restricción manual permanece hasta levantamiento explícito, que también exige cumplir el umbral. Mientras exista restricción se impide crear facturas nuevas.
- Una promesa puede ser por factura o general de cliente. Solo una activa por factura y una general por cliente. Un pago se atribuye como máximo a una promesa elegible por fecha: primero la específica de la factura y, si no existe una elegible, la general. Se cumple al alcanzar el monto; se incumple después del vencimiento si no lo alcanzó. El excedente no se reparte a otra promesa. Esta estrategia detallada queda documentada para revisión de Jack.
- Recordatorios se registran y simulan con historial; no envían mensajes externos. El sistema usa la fecha local del servidor para evaluación. El dashboard público no admite reconstrucción histórica: rechaza `as_of` diferente de hoy. Las pruebas internas pueden invocar los servicios con fechas controladas.

La referencia original contiene reglas y dependencias distintas, documentadas en `docs/discovery.md`; no se copiaron sus datos ni se presupone equivalencia funcional completa.


## Fase 4.3 — catálogo y facturas detalladas

Fase 4.3: bienes y servicios activos pueden generar líneas. Precio y descripción de línea se conservan históricamente. ITBMS académico 0% o 7% se aplica al subtotal, con redondeo a centavos; factura manual conserva su monto final sin impuesto agregado. Las restricciones vigentes se aplican a ambas modalidades.

El impuesto se calcula en centavos como `(subtotal_centavos * tasa + 50) // 100`, redondeo a centavo más cercano con mitad hacia arriba. Cantidad entera positiva confirmada por Jack.
