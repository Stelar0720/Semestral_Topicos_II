# CobraTo — backlog priorizado e issues locales propuestos

Todos los estados: **propuesto, sin issue publicado ni implementación**. Prioridades sujetas a aprobación de Jack. La primera historia es una solicitud de decisión, no una aprobación ya realizada.

## COB-001 — Descubrimiento y aprobación

- Historia: Como director/usuario de cobros, quiero revisar hallazgos y aprobar alcance y políticas para gestionar y demostrar cartera.
- Aceptación: Jack documenta decisión explícita.
- Prioridad: P0; dependencias: —; agente responsable propuesto: Analyst.
- Estado: propuesta. Issue propuesto: `COB-001: Descubrimiento y aprobación`; sin publicar.

## COB-002 — Esqueleto local

- Historia: Como director/usuario de cobros, quiero preparar aplicación independiente y migraciones para gestionar y demostrar cartera.
- Aceptación: Arranca localmente y migra base vacía.
- Prioridad: P0; dependencias: COB-001; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-002: Esqueleto local`; sin publicar.

## COB-003 — Clientes

- Historia: Como director/usuario de cobros, quiero crear y consultar clientes ficticios para gestionar y demostrar cartera.
- Aceptación: Validar datos y condición permitida; persiste.
- Prioridad: P0; dependencias: COB-002; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-003: Clientes`; sin publicar.

## COB-004 — Facturas y condiciones

- Historia: Como director/usuario de cobros, quiero registrar facturas con vencimiento determinista para gestionar y demostrar cartera.
- Aceptación: Condiciones 0/15/30/45/60 calculan fecha acordada.
- Prioridad: P0; dependencias: COB-003; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-004: Facturas y condiciones`; sin publicar.

## COB-005 — Pagos y saldos

- Historia: Como director/usuario de cobros, quiero registrar pagos parciales y completos para gestionar y demostrar cartera.
- Aceptación: Saldo correcto; rechazar negativos, sobrepago y duplicados.
- Prioridad: P0; dependencias: COB-004; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-005: Pagos y saldos`; sin publicar.

## COB-006 — Antigüedad y morosidad

- Historia: Como director/usuario de cobros, quiero clasificar cartera por fecha y saldo para gestionar y demostrar cartera.
- Aceptación: Bandas excluyentes; moroso según política aprobada.
- Prioridad: P0; dependencias: COB-005; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-006: Antigüedad y morosidad`; sin publicar.

## COB-007 — Dashboard

- Historia: Como director/usuario de cobros, quiero mostrar indicadores de cartera para gestionar y demostrar cartera.
- Aceptación: Totales y bandas concilian con detalle.
- Prioridad: P0; dependencias: COB-006; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-007: Dashboard`; sin publicar.

## COB-008 — Promesas

- Historia: Como director/usuario de cobros, quiero registrar y evaluar promesas para gestionar y demostrar cartera.
- Aceptación: Estados y fechas aplican reglas aprobadas.
- Prioridad: P0; dependencias: COB-005; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-008: Promesas`; sin publicar.

## COB-009 — Alertas y recordatorios

- Historia: Como director/usuario de cobros, quiero evaluar alertas y simular comunicaciones para gestionar y demostrar cartera.
- Aceptación: Sin duplicados activos; sin envío externo.
- Prioridad: P0; dependencias: COB-006, COB-008; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-009: Alertas y recordatorios`; sin publicar.

## COB-010 — Restricciones de crédito

- Historia: Como director/usuario de cobros, quiero gestionar restricciones con control humano para gestionar y demostrar cartera.
- Aceptación: Aplicación y levantamiento auditados conforme a política.
- Prioridad: P0; dependencias: COB-006; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-010: Restricciones de crédito`; sin publicar.

## COB-011 — Políticas configurables

- Historia: Como director/usuario de cobros, quiero administrar parámetros de cobro para gestionar y demostrar cartera.
- Aceptación: Valores validados y persistentes afectan evaluaciones.
- Prioridad: P0; dependencias: COB-002; agente responsable propuesto: Developer.
- Estado: propuesta. Issue propuesto: `COB-011: Políticas configurables`; sin publicar.

## COB-012 — Pruebas y CI

- Historia: Como director/usuario de cobros, quiero implementar pruebas automáticas y proponer ci para gestionar y demostrar cartera.
- Aceptación: Casos críticos reproducibles; CI cuando se autorice remoto.
- Prioridad: P0; dependencias: COB-004 a COB-011; agente responsable propuesto: QA.
- Estado: propuesta. Issue propuesto: `COB-012: Pruebas y CI`; sin publicar.

## COB-013 — Demo y revisión

- Historia: Como director/usuario de cobros, quiero preparar datos ficticios y recorrido verificable para gestionar y demostrar cartera.
- Aceptación: Recorrido validado y revisión independiente documentada.
- Prioridad: P0; dependencias: COB-007 a COB-012; agente responsable propuesto: Reviewer.
- Estado: propuesta. Issue propuesto: `COB-013: Demo y revisión`; sin publicar.

## COB-014 — Asistente MCP

- Historia: Como director/usuario de cobros, quiero evaluar asistente explicativo de cartera para gestionar y demostrar cartera.
- Aceptación: Propuesta de lectura sin decisiones ni cifras autónomas.
- Prioridad: P2; dependencias: COB-007; agente responsable propuesto: Architect.
- Estado: propuesta. Issue propuesto: `COB-014: Asistente MCP`; sin publicar.

