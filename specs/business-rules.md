# Reglas de negocio implementadas

El código de `app/services.py` y `app/main.py` es la referencia de esta versión. Las reglas son simplificaciones académicas, pendientes de validación por Jack; no se presentan como política empresarial aprobada.

- La fecha de vencimiento se calcula al crear factura: emisión más 0, 15, 30, 45 o 60 días calendario, según la condición del cliente. Cambios posteriores del cliente no modifican el vencimiento almacenado.
- Saldo = total en centavos menos pagos. Se rechazan pagos no positivos, superiores al saldo, con referencia duplicada, anteriores a emisión o futuros. El pago se registra con transacción y bloqueo de escritura SQLite.
- Atraso = máximo entre cero y días desde vencimiento, si hay saldo. Hoy pertenece a vigente. Bandas: vigente, 1–7, 8–15, 16–30, 31–60 y más de 60. Para morosidad se exige que el atraso supere los días de tolerancia configurados; una factura puede figurar vencida en su estado antes de superar esa tolerancia.
- La política inicial establece tolerancia 0, crítico 60, bloqueo 30, levantamiento 0 y preventivo 7 días. Se valida que el umbral de levantamiento sea menor que el de bloqueo.
- Se generan alertas por mora después de tolerancia y por vencimiento próximo dentro del intervalo preventivo, incluido el día de vencimiento; se reutiliza una alerta por factura/tipo y se resuelve cuando deja de aplicar. La severidad crítica depende del umbral de días críticos.
- Una restricción automática se aplica al alcanzar el umbral de bloqueo y se levanta al bajar al umbral configurado; ambos eventos quedan registrados. Una restricción manual permanece hasta levantamiento explícito, que también exige cumplir el umbral. Mientras exista restricción se impide crear facturas nuevas.
- Una promesa puede ser por factura o general de cliente. Solo una activa por factura y una general por cliente. Los pagos registrados con fecha entre creación y vencimiento se atribuyen primero a promesa activa de factura y, si no existe, a una general. Se cumple al alcanzar el monto; se incumple después del vencimiento si no lo alcanzó. No se reparten excedentes de un pago entre promesas. Estas reglas requieren validación humana.
- Recordatorios se registran y simulan con historial; no envían mensajes externos. El sistema usa la fecha local del servidor para evaluación; `as_of` de dashboard afecta la consulta y no cambia estados de promesas.

La referencia original contiene reglas y dependencias distintas, documentadas en `docs/discovery.md`; no se copiaron sus datos ni se presupone equivalencia funcional completa.
