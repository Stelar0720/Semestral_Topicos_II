# CobraTo — demostración y trazabilidad académica

## Resultado de fase 4

El recorrido fue ejecutado en navegador y en una instalación temporal aislada: Bosque pasó de $3,800 a $3,700 tras un pago de $100 y a $0 tras el pago final; la cartera pasó de $9,500 a $5,700 y la restricción se levantó. La prueba no equivale a aceptación de Jack. Detalle, advertencias y restauración en [VALIDACION.md](phase4/VALIDACION.md). Para la sustentación de cuatro minutos: mostrar dashboard, ficha y alerta de Bosque, promesa y pago parcial, completar el pago y volver al dashboard; explicar que los datos y notificaciones son ficticios/simulados.

## Recorrido de presentación

1. Inicializar la demo y arrancar el servidor siguiendo README; abrir el dashboard.
2. Entrar en Clientes y seleccionar **Bosque Digital (demo)**, moroso y restringido. Consultar factura vencida, historial de restricciones y alertas.
3. Crear una promesa asociada a la factura por un importe no superior a su saldo. Registrar un pago parcial igual al importe de la promesa; revisar saldo, cumplimiento e indicadores.
4. Registrar el pago del saldo restante y comprobar el levantamiento automático de la restricción por política y su historial.
5. Consultar recordatorios y simular una notificación; revisar su historial. Mostrar políticas y pruebas.
6. Detener el servidor y restaurar la demo con el comando de README antes de repetir.

El 13 de diciembre de 2026 se ejecutó el recorrido de cartera, alerta, promesa, pagos, indicadores y levantamiento mediante solicitudes HTTP contra el servidor local; la demo se restauró después. El navegador del entorno no estuvo disponible, por lo que falta la comprobación visual y de interacción por Jack. Los montos y fechas son ficticios y relativos al día de ejecución.

## Matriz de cumplimiento

| Elemento | Estado | Evidencia real / pendiente |
|---|---|---|
| Repositorio Git | Completo | Repositorio público vinculado y ramas publicadas; ver github-evidence.md |
| Ramas | Parcial | main, develop, feature y fix publicadas; aceptación final pendiente |
| Issues | Parcial | 16 issues retrospectivos publicados y asociados al Project; validación final pendiente |
| Commits humanos y agentes | Parcial | Commits reales de documentación y agentes; aprobación humana registrada en log, sin commit humano atribuido falsamente |
| PR o equivalente | Parcial | Revisión local en `review.md` y PR borrador #17; sin fusión ni aprobación |
| Historial de cambios | Completo | CHANGELOG y commits locales |
| Pruebas unitarias | Completo | pytest de reglas, pagos y fronteras; resultados en review.md |
| Pruebas automatizadas | Completo | pytest local y GitHub Actions: 38 aprobadas en develop para ee11dec; ver phase4/VALIDACION.md |
| Modelo de datos | Completo | SQLAlchemy y specs/data-model.md |
| Arquitectura original y final | Parcial | Diagrama final PNG/SVG/Draw.io creado; falta original enviado al profesor y validación final |
| README | Completo | Instalación, inicialización, ejecución, pruebas y restauración |
| AI Development Log | Parcial | Intervenciones reales y decisiones registradas; seguimiento continuo pendiente |
| Especificaciones | Parcial | Documentadas y actualizadas; validación de Jack pendiente |
| Multiagentes | Parcial | Architect, Developer, QA y Reviewer reales; aceptación humana pendiente |
| Skills | Parcial | Guías locales empleadas; mejora continua pendiente |
| MCP cuando corresponda | Parcial | Sin MCP en producto por decisión humana; uso de herramientas del entorno documentado en log |
| Demostración funcional | Parcial | Flujo visual y HTTP en copia aislada; aceptación personal de Jack pendiente |

Completo significa evidencia disponible para ese elemento, no aprobación total del proyecto.

## Fase 4.1 — Horizonte ficticio
Con la demo restaurada, Horizonte presenta saldo total USD 12,000 y vencido USD 11,000, con 15 días de atraso; el umbral general es USD 10,000. Su restricción y alerta se originan por saldo vencido. Registrar USD 2,000 en DEMO-007 deja USD 9,000 vencidos y levanta esta restricción si no hay otra causa. No usar datos reales.

## Fase 4.3 — catálogo y facturas
Con una base limpia crear un cliente ficticio, un bien y un servicio. Registrar 2 bienes a USD 350 y un servicio a USD 250: subtotal USD 950, ITBMS 7% USD 66.50 y total USD 1,016.50. Al registrar un pago de USD 100 el saldo es USD 916.50. Se verificó en navegador aislado; la semilla demo conserva Bosque y Horizonte.

## Recorrido de facturas — fase 4.4.1
Abrir Facturas, seleccionar Nuevo, cliente y productos; comprobar vencimiento e ITBMS, registrar y abrir el detalle. Registrar un pago y observar el saldo actualizado. Para datos ficticios solamente.
