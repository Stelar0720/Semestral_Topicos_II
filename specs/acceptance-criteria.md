# Aceptación y plan de pruebas — diseño, no ejecución

Los siguientes casos proponen comportamiento y requieren aprobación de las reglas relacionadas. QA implementará pytest aislado con fechas controladas y SQLite temporal; no hay resultados de ejecución en esta fase.

| Escenario | Dado / cuando | Resultado esperado propuesto |
|---|---|---|
| Vencimientos | emisión y condiciones 0/15/30/45/60 | fechas correctas, incluidos cambio de mes y año |
| Fronteras | corte antes, el mismo día y día posterior | vigente, vigente y 1 día vencido |
| Bandas | atrasos 1,7,8,15,16,30,31,60,61 | una sola banda correcta y suma coherente |
| Crédito | crear con cada condición y una inválida | fechas válidas; rechazar condición inválida |
| Pago parcial | factura 10000 centavos y pago 4000 | saldo 6000, persiste tras recarga |
| Pago completo | saldo 6000, pago 6000 | saldo cero; deja de figurar como morosa |
| Saldo negativo | pago cero, negativo, duplicado o mayor al saldo; pagos concurrentes | rechazo sin cambios parciales ni saldo negativo |
| Morosidad | cliente con facturas vigentes/vencidas y pagadas | moroso solo si existe saldo vencido positivo |
| Alertas | corte y umbrales configurados; evaluación repetida | tipos y severidad correctos; no duplicar activas |
| Promesas | pagos atribuibles cumplen/no cumplen monto y fecha pasa | cumplida/incumplida según política aprobada; probar parcial y sin pago |
| Restricciones | umbral satisfecho y acción humana; luego levantar | historial de ambas acciones y motivo; sin bloqueo autónomo |
| Dashboard | sumar datos de facturas y comparar bandas | total pendiente y vencido concilian con detalle, sin sumar monedas distintas |
| Persistencia | crear y reiniciar proceso | clientes, pagos, políticas y estados se conservan |
| Notificaciones | generar recordatorio | visible como simulado; ningún envío real |
| Integración IA | adaptador ausente o proveedor falla | cartera funciona; IA no escribe ni determina importes |

Estrategia adicional: pruebas de API con base temporal y migraciones, casos de permisos si se aprueban, recorrido manual con datos sintéticos y CI tras autorización de remoto. QA documentará comandos, entorno, resultado y fecha sin atribuir éxito previo. La suite original requiere Odoo y no fue ejecutada.
