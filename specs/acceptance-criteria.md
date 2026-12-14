# Aceptación y pruebas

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
