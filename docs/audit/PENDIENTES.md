# Incidencias y plan propuesto para fase 4

**Nota posterior, fase 4:** esta matriz conserva los hallazgos originales de fase 3. El estado actualizado de P-001 a P-012 está en `../../PROJECT_STATUS.md` y la evidencia nueva en `../phase4/VALIDACION.md`; no se borraron los registros históricos.

Ningún defecto se corrigió en fase 3. P0 se reserva a bloqueo demostrado de ejecución/demo o requisito obligatorio imposible de cumplir; no se observó un bloqueo de ejecución en la API aislada. El cierre académico continúa pendiente.

| ID | Prioridad / estado | Hallazgo y evidencia | Impacto / archivos | Corrección recomendada y aceptación |
|---|---|---|---|---|
| P-001 | P1 / abierto | `detail()` abre `promiseForm()` sin pasar `activeClient`; opciones seleccionan primer cliente | `app/static/app.js`; promesa puede atribuirse a cliente distinto | preseleccionar y filtrar factura del cliente; prueba visual/automática desde Bosque y otro cliente |
| P-002 | P1 / abierto | `dashboard(as_of)` utiliza `balance()` con pagos posteriores; reproducción 10000 − pago posterior 4000 = 6000 al corte anterior | `app/services.py`, `app/main.py`; consulta histórica ambigua | Jack define si corte histórico o solo antigüedad; documentar y probar semántica elegida, incluyendo facturas posteriores |
| P-003 | P1 / abierto | `main` no contiene `app/`; PR #17 borrador sin checks y Actions sin ejecuciones | GitHub, workflow; entrega desde rama predeterminada incompleta | tras autorización, revisar/integrar estrategia y ejecutar CI; evidencia de corrida real y rama de entrega funcional |
| P-004 | P1 / abierto | no se pudo abrir navegador; pruebas visuales y aceptación de Jack no realizadas | UI y demo; riesgo de fallo en sustentación | ejecutar lista en VALIDACION_FUNCIONAL, registrar observaciones y aceptación |
| P-005 | P1 / abierto | instructivo pide diagrama final y exposición de arquitectura original/final si cambió; solo diagramas textuales | `specs/architecture.md`, historial 0b8552e | preparar diagramas gráficos verificables y diapositivas; Jack valida contenido |
| P-006 | P1 / abierto | `CobraTo.zip` inspeccionado: 4181 entradas, 3925 bajo `.venv`, sin `docs/github-evidence.md` | ZIP anterior; paquete desactualizado y pesado | generar paquete nuevo tras aprobación, sin entorno, cachés ni bases; verificar inventario y documentos |
| P-007 | P1 / abierto | `docs/github-evidence.md` dice todos issues abiertos; #15 está cerrado; `specs/architecture.md` afirma no publicado pese a workflow en develop; backlog conserva estados históricos | documentación y trazabilidad | actualizar estados con fecha y preservar historia; verificar enlaces y GitHub |
| P-008 | P1 / abierto | `requirements.txt` usa rangos; no lock, instalación limpia no probada; `create_all` no migra | reproducibilidad y evolución de esquema | fijar/validar dependencias o documentar resolución y probar instalación limpia; definir migración si se reutiliza BD |
| P-009 | P1 / abierto | Project privado, commits bajo identidad Git configurada de Jack, aprobación/entrega no evidenciadas | evidencia académica; acceso del profesor y atribución | Jack decide acceso y valida trazabilidad sin reescritura; verificar acceso y reconocimiento del registro |
| P-010 | P1 / abierto | faltan pruebas de interfaz, promesas generales simultáneas, día/zona horaria y reinicio de proceso; coverage no instalado | tests; defectos no detectados | diseñar casos significativos y registrar resultados sin afirmar cobertura inexistente |
| P-011 | P1 / abierto | instructivo exige `specs/ai-log` y presentación ≤4 min/≤5 diapositivas; log actual está en `docs/ai-log.md`; envío previo del tema no evidenciado | specs, documentación y presentación | confirmar equivalencia o incorporar referencia conforme a instructivo, preparar presentación y evidenciar envío/decisión |
| P-012 | P2 / abierto | advertencia Starlette/httpx y mejora de ergonomía en mensajes | tests/dependencias; ruido de mantenimiento | investigar actualización compatible y repetir suite sin alterar alcance |

Decisiones de Jack: semántica de fecha histórica; aprobación de reglas de bloqueo y promesas; visibilidad del Project; autorización de integración PR; validación visual y paquete de entrega. Las tareas se proponen, no se realizaron.
