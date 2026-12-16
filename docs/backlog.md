# CobraTo — backlog priorizado e issues locales propuestos

**Fase 4:** correcciones de auditoría P-001 y P-002 vinculadas a [#21](https://github.com/Stelar0720/Semestral_Topicos_II/issues/21) y [#20](https://github.com/Stelar0720/Semestral_Topicos_II/issues/20), implementadas en `c50bc02` y sujetas a revisión y aceptación. Los estados posteriores a la consulta se verifican en Project; esta anotación no cierra issues. El historial de prioridades y propuestas se conserva abajo.

Estado de fase 2.5: Jack autorizó el prototipo y su gestión en GitHub. Los issues COB-001 a COB-013 fueron creados retrospectivamente después de los commits; COB-014 permanece excluido. Los números y estados actuales se relacionan en [evidencia GitHub](github-evidence.md). COB-002 a COB-013 requieren validación visual y aceptación final. P0: COB-002 a COB-007, COB-009 (alertas), COB-010 y COB-012; P1: COB-008, recordatorios de COB-009, COB-011 y COB-013; P2: exportaciones y mejoras secundarias no incluidas. Las menciones históricas de «issue propuesto» en las historias reflejan la planificación previa a GitHub.

## COB-018 — Restricción por saldo vencido

- Historia: Como gestor, quiero restringir el crédito al alcanzar un umbral de saldo vencido, para controlar el riesgo de cartera.
- Aceptación: regla independiente por antigüedad o saldo; umbral general y particular; alerta sin duplicación; levantamiento solo cuando corresponda; importes en centavos; preservación de bloqueo manual.
- Prioridad: P0; dependencias: COB-003, COB-005, COB-009 y COB-010; responsable: Developer Agent; issue real [#22](https://github.com/Stelar0720/Semestral_Topicos_II/issues/22); revisión y aceptación pendientes.

## COB-001 — Descubrimiento y aprobación

- Historia: Como director/usuario de cobros, quiero revisar hallazgos y aprobar alcance y políticas para gestionar y demostrar cartera.
- Aceptación: Jack documenta decisión explícita.
- Prioridad: P0; dependencias: —; agente responsable propuesto: Analyst.
- Estado: autorización de fase 2 recibida; validación final pendiente. Issue local: `COB-001: Descubrimiento y aprobación`; sin publicar.

## COB-002 — Esqueleto local

- Historia: Como director/usuario de cobros, quiero preparar aplicación independiente y base persistente para gestionar y demostrar cartera.
- Aceptación: Arranca localmente y crea las tablas de una base nueva; migraciones pendientes para cambios futuros.
- Prioridad: P0; dependencias: COB-001; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-002: Esqueleto local`; sin publicar.

## COB-003 — Clientes

- Historia: Como director/usuario de cobros, quiero crear y consultar clientes ficticios para gestionar y demostrar cartera.
- Aceptación: Validar datos y condición permitida; persiste.
- Prioridad: P0; dependencias: COB-002; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-003: Clientes`; sin publicar.

## COB-004 — Facturas y condiciones

- Historia: Como director/usuario de cobros, quiero registrar facturas con vencimiento determinista para gestionar y demostrar cartera.
- Aceptación: Condiciones 0/15/30/45/60 calculan fecha acordada.
- Prioridad: P0; dependencias: COB-003; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-004: Facturas y condiciones`; sin publicar.

## COB-005 — Pagos y saldos

- Historia: Como director/usuario de cobros, quiero registrar pagos parciales y completos para gestionar y demostrar cartera.
- Aceptación: Saldo correcto; rechazar negativos, sobrepago y duplicados.
- Prioridad: P0; dependencias: COB-004; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-005: Pagos y saldos`; sin publicar.

## COB-006 — Antigüedad y morosidad

- Historia: Como director/usuario de cobros, quiero clasificar cartera por fecha y saldo para gestionar y demostrar cartera.
- Aceptación: Bandas excluyentes; moroso según política aprobada.
- Prioridad: P0; dependencias: COB-005; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-006: Antigüedad y morosidad`; sin publicar.

## COB-007 — Dashboard

- Historia: Como director/usuario de cobros, quiero mostrar indicadores de cartera para gestionar y demostrar cartera.
- Aceptación: Totales y bandas concilian con detalle.
- Prioridad: P0; dependencias: COB-006; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-007: Dashboard`; sin publicar.

## COB-008 — Promesas

- Historia: Como director/usuario de cobros, quiero registrar y evaluar promesas para gestionar y demostrar cartera.
- Aceptación: Estados y fechas aplican reglas aprobadas.
- Prioridad: P1; dependencias: COB-005; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-008: Promesas`; sin publicar.

## COB-009 — Alertas y recordatorios

- Historia: Como director/usuario de cobros, quiero evaluar alertas y simular comunicaciones para gestionar y demostrar cartera.
- Aceptación: Sin duplicados activos; sin envío externo.
- Prioridad: P0; dependencias: COB-006, COB-008; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-009: Alertas y recordatorios`; sin publicar.

## COB-010 — Restricciones de crédito

- Historia: Como director/usuario de cobros, quiero gestionar restricciones con control humano para gestionar y demostrar cartera.
- Aceptación: Aplicación y levantamiento auditados conforme a política.
- Prioridad: P0; dependencias: COB-006; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-010: Restricciones de crédito`; sin publicar.

## COB-011 — Políticas configurables

- Historia: Como director/usuario de cobros, quiero administrar parámetros de cobro para gestionar y demostrar cartera.
- Aceptación: Valores validados y persistentes afectan evaluaciones.
- Prioridad: P1; dependencias: COB-002; agente responsable propuesto: Developer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-011: Políticas configurables`; sin publicar.

## COB-012 — Pruebas y CI

- Historia: Como director/usuario de cobros, quiero implementar pruebas automáticas y proponer ci para gestionar y demostrar cartera.
- Aceptación: Casos críticos reproducibles; workflow creado, ejecución remota pendiente.
- Prioridad: P0; dependencias: COB-004 a COB-011; agente responsable propuesto: QA.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-012: Pruebas y CI`; sin publicar.

## COB-013 — Demo y revisión

- Historia: Como director/usuario de cobros, quiero preparar datos ficticios y recorrido verificable para gestionar y demostrar cartera.
- Aceptación: Recorrido validado y revisión independiente documentada.
- Prioridad: P1; dependencias: COB-007 a COB-012; agente responsable propuesto: Reviewer.
- Estado: implementada; validación visual y aceptación humana pendientes. Issue propuesto: `COB-013: Demo y revisión`; sin publicar.

## COB-014 — Asistente MCP (excluido)

- Estado: excluido por decisión expresa de Jack en fase 2. No implementar asistentes, LLM ni MCP en el producto. La IA y herramientas disponibles se limitan al proceso de desarrollo.

## Pendientes posteriores

- COB-015: auditoría final independiente; P0, Reviewer; depende de COB-012/013; [issue #8](https://github.com/Stelar0720/Semestral_Topicos_II/issues/8), Todo. Aceptación: hallazgos y resolución verificables.
- COB-016: validación visual y ensayo de presentación; P0, Human; depende de COB-012/013; [issue #3](https://github.com/Stelar0720/Semestral_Topicos_II/issues/3), Todo. Aceptación: recorrido visual y observaciones de Jack.
- COB-017: preparación de entrega académica; P1, Human; depende de COB-012/013; [issue #7](https://github.com/Stelar0720/Semestral_Topicos_II/issues/7), Todo. Aceptación: rúbrica, enlaces y entregables verificados.


## COB-019 — Catálogo y facturas detalladas

- Historia: Como responsable de gestión de cobros, quiero crear productos y servicios y utilizarlos en facturas, para registrar operaciones comerciales completas y demostrar su impacto en cuentas por cobrar.
- Aceptación: catálogo con búsqueda, filtros y archivado; factura manual y detallada; ITBMS 0/7% en centavos con redondeo al centavo más cercano (mitad hacia arriba); datos históricos; motor de cobros y bloqueo respetados; inicialización limpia y demo segura.
- Prioridad P0; dependencias COB-003, COB-004, COB-005, COB-010 y COB-018; responsable Developer Agent; issue [#23](https://github.com/Stelar0720/Semestral_Topicos_II/issues/23), rama feature/COB-019-productos-facturas. Implementado; revisión y aceptación humana pendientes.

## Observación COB-019 — experiencia de facturas
Como usuario quiero navegar entre listado y documento individual para registrar y consultar facturas y pagos. Criterios: filtros, líneas, registro directo, descarte advertido, historial y pago en vista individual. Prioridad P1; depende de COB-019; responsable Developer Agent; [issue #25](https://github.com/Stelar0720/Semestral_Topicos_II/issues/25). Implementación y revisión técnica completadas; revalidación de Jack pendiente.
