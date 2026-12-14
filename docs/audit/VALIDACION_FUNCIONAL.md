# Validación funcional — 2026-12-13

Código `develop` b732287; únicamente datos ficticios en SQLite temporal. No se utilizó ni restauró la base de demostración del usuario.

| Área | Evidencia | Límite |
|---|---|---|
| Arranque | Uvicorn con `DATABASE_URL` en directorio temporal; GET `/` y `/api/dashboard` HTTP 200, saldo inicial 0; salida 0 | no valida instalación limpia |
| Dashboard y antigüedad | QA comparó sumas y bandas en suite; escenario Bosque redujo total en 10000 centavos tras pago | consulta `as_of` usa saldos actuales; ver P-002 |
| Clientes y condiciones | creación, edición, plazos y conservación de vencimiento en pruebas API | validación visual pendiente |
| Facturas y cuenta | listado/detalle e historial de pagos mediante API; pruebas de vencimiento | sin reporte de estado de cuenta exportable |
| Pagos | parciales, completos, sobrepago y concurrencia en pytest | sin verificación visual |
| Morosidad y restricciones | QA observó Bosque moroso/restringido, alerta activa y levantamiento tras pago total con historial | reglas requieren aprobación de Jack |
| Promesas | QA creó promesa Bosque, pagó 10000 centavos y observó cumplimiento; pruebas de incumplimiento | formulario no preselecciona cliente del detalle, P-001 |
| Recordatorios y alertas | API de creación/simulación/historial y alertas preventivas/idempotentes probadas | no hay correo externo por diseño |
| Configuración | consulta y actualización de umbrales probadas | cambios de política requieren validación humana |
| Persistencia | reconexión SQLite desde prueba; restauración segura en base marcada temporal | no se probó reinicio real de servidor |

QA repitió escenario Bosque en `TestClient` con seed apuntando exclusivamente a archivo temporal y terminó salida 0. La primera ejecución comprobó todos los pasos pero falló en limpieza por archivo SQLite abierto; la repetición cerró el motor y completó. El servidor local aislado también se ejecutó separadamente. Ninguno equivale a validación visual.

## Lista manual para Jack

1. Seguir README e inicializar antes de arrancar; abrir dashboard y comprobar que se muestran cifras y bandas.
2. Abrir Bosque Digital, revisar cliente moroso, facturas, alerta y restricción; comprobar el cliente seleccionado al crear una promesa.
3. Registrar promesa y pago parcial; comprobar saldo y dashboard. Registrar saldo restante y comprobar levantamiento e historial.
4. Probar filtros, edición de cliente, condiciones, recordatorios simulados y configuración; revisar pantallas en móvil y teclado.
5. Detener el servidor y restaurar únicamente la demo marcada; repetir si es necesario. Anotar resultado y fecha, sin datos reales.

No se pudo acceder al host de navegador del entorno; no se afirma que los pasos anteriores hayan sido validados visualmente.
