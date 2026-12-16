# Aceptación y pruebas

## COB-018 — cambio de fase 4.1
Verificar tabla de nueve combinaciones del requerimiento aprobado: comparación inclusiva al centavo, antigüedad o monto, exclusión de vigente/pagado y aislamiento entre clientes. Probar excepciones individuales, eliminación, cambios de política, pagos que suprimen una o ambas causas, retención manual, alertas idempotentes/resueltas/reactivadas, persistencia e inicialización segura. Registrar ejecución real en evidencia de fase 4.1; los 38 resultados de fase 4 no prueban este cambio.

**Fase 4, 2026-12-14:** QA ejecutó 38 pruebas aprobadas (una advertencia) y se verificó el recorrido visual de Bosque en copia aislada. El detalle, las limitaciones y la ejecución limpia están en `../docs/phase4/VALIDACION.md`. La aceptación de Jack sigue pendiente; los resultados históricos de fase 3 se conservan más abajo y en `../docs/audit/TEST_RESULTS.txt`.

QA reportó **23 pruebas automatizadas satisfactorias** para la implementación actual. La suite usa pytest, API de prueba y SQLite aislado; consultar `tests/` y el registro de ejecución para comandos y evidencia. Esta cifra no implica cobertura total ni aceptación académica por Jack. No se ha realizado revisión visual en navegador ni recorrido de presentación validado.

| Escenario | Criterio y evidencia |
|---|---|
| Vencimiento y condiciones | cinco condiciones y cambio de año; pruebas parametrizadas en `tests/test_collection_api.py` |
| Antigüedad y morosidad | fronteras de bandas, totales y tolerancia; pruebas de API |
| Pagos | parciales, completos, inválidos, duplicados y concurrentes; pruebas de API |
| Alertas | idempotencia, preventiva y resolución por pago; pruebas de API |
| Promesas | cumplimiento e incumplimiento; prueba de API con fecha controlada en base aislada |
| Restricciones | bloqueo y levantamiento automático, bloqueo manual y levantamiento explícito; pruebas de API |
| Dashboard | totales y bandas coherentes con cartera; pruebas de API |
| Persistencia | consulta de archivo SQLite desde conexión nueva; prueba de API |
| Recordatorios | simulación e historial; prueba de API |
| Datos demo | semilla ficticia; `tests/test_demo_seed.py` |

Pendientes: revisión visual y accesibilidad, validación humana de reglas y recorrido completo, casos adicionales de promesas generales y condiciones temporales, migración de esquemas existentes y ejecución de CI si se autoriza. El módulo Odoo original y sus pruebas no se ejecutaron durante el descubrimiento.


## Fase 4.3 — catálogo y facturas detalladas

Fase 4.3: crear/editar/archivar/reactivar productos, facturar líneas con impuesto 0 o 7%, mantener datos históricos, rechazar productos archivados y clientes restringidos, probar pagos y dashboard, e iniciar tanto limpio como con demo ficticia.

## Revalidación de experiencia 4.4.1
Desde Facturas se busca y abre el listado o el documento; la creación requiere líneas, calcula totales y comprueba crédito; descartar avisa si hay cambios; los registros históricos y pagos se consultan desde el documento. La revalidación personal del director está pendiente.
