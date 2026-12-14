# Especificación del AI Development Log

## Propósito y alcance

El registro [`docs/ai-log.md`](../docs/ai-log.md) documenta de manera verificable cómo la inteligencia artificial y las personas contribuyen al desarrollo académico de CobraTo. Esta especificación define su mantenimiento; no duplica ni reemplaza el historial. La IA y los agentes son herramientas de desarrollo: el producto no contiene chatbots, asistentes, APIs de LLM ni una integración MCP artificial.

## Información mínima por intervención

Cada entrada debe registrar fecha; fase; participante o agente real; modelo cuando sea conocido; objetivo e instrucción; archivos analizados o modificados; resultados; validaciones con comandos y resultados cuando correspondan; errores, correcciones y limitaciones; decisiones humanas efectivamente recibidas; y próximo paso. Cuando no exista evidencia o un dato no se conozca, indicarlo como pendiente o desconocido.

## Protocolo

1. Conservar las entradas anteriores y agregar una entrada para cada intervención relevante, sin reescribir la historia para simular una cronología.
2. Diferenciar contribuciones de Jack, del asistente principal y de cada agente realmente ejecutado. No atribuir decisiones o aprobaciones a una persona sin evidencia.
3. Registrar herramientas, skills y MCP solo cuando se utilicen realmente; documentar su papel en el proceso y sus límites. Las etiquetas de rol no son identidades autónomas de GitHub.
4. Enlazar evidencias existentes, como especificaciones, commits, issues, reportes y pruebas. No presentar propuestas, ejecución pendiente o resultados históricos como validación actual.
5. Excluir credenciales, datos empresariales y datos reales de clientes. Utilizar información ficticia en la aplicación y las evidencias de demostración.
6. Tras validar una intervención, actualizar también `PROJECT_STATUS.md` conforme al protocolo de `AGENTS.md`; diferenciar cambios locales, registrados en Git y publicados.

Jack García es responsable de las decisiones y la aceptación del proyecto. El registro no sustituye su aprobación ni un acta de aceptación.
