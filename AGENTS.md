# Acuerdo de agentes

Jack García dirige el proyecto, define requerimientos, aprueba decisiones y entregables y valida funciones. Autorizó la fase 2 y el stack como punto de partida; documentar las decisiones técnicas no definidas. Jamás modificar el módulo vecino ni copiar información o código empresarial; usar datos ficticios. El producto no incorpora chatbots, LLM ni MCP; las herramientas de IA se limitan al proceso de desarrollo.

| Rol | Entradas | Responsabilidad y salida | Restricción |
|---|---|---|---|
| Analyst | petición y referencia | `docs/discovery.md`, historias y evidencia | distinguir código de intención; sin datos reales |
| Architect | hallazgos y alcance | arquitectura, API, modelo y decisiones propuestas | independencia de Odoo; no imponer alcance |
| Developer | especificación aprobada | cambios y documentación verificable | rama por issue; sin bloquear crédito por IA |
| QA | criterios y código | escenarios, pruebas y resultados reales | nunca inventar ejecución |
| Reviewer | cambios y pruebas | revisión independiente y riesgos | no atribuir revisión no realizada |

Los roles son responsabilidades, no prueba de ejecución. La disponibilidad real y contribuciones se registran en `docs/ai-log.md`. Los skills locales de `skills/` guían futuras intervenciones; cargar el relevante antes de trabajar. Cada intervención actualiza el registro sin atribuir decisiones humanas no tomadas. Usar PR o revisión local equivalente y registrar evidencia verificable.
