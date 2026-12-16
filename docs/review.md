# Revisión local independiente — COB-013

## Fase 4 — revisión posterior

Reviewer Agent inspeccionó independientemente las correcciones y los diagramas. Identificó que el valor inicial de levantamiento debía cambiar de 0 a 29 para que desaparezca el bloqueo automático al bajar del umbral 30; Developer lo ajustó y QA probó también la conservación de bloqueos manuales y políticas personalizadas. Las bases preexistentes mantienen su configuración. P-001/P-002 y la atribución de una sola promesa por pago fueron revisadas; resultados actuales y límites de la validación visual en `phase4/VALIDACION.md`. Sin aprobación de Jack ni revisión remota atribuida.

Fecha: 2026-12-13. Reviewer independiente examinó backend, reglas, semilla, interfaz y pruebas sin modificar archivos; coordinador verificó hallazgos y Developer corrigió los tres primeros. No se ha creado un PR remoto.

Actualización de fase 2.5: el [PR #17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) es posterior a esta revisión local y sigue en borrador, sin aprobación ni fusión. La auditoría final se sigue en el [issue #8](https://github.com/Stelar0720/Semestral_Topicos_II/issues/8).

| Hallazgo | Resultado |
|---|---|
| Fecha arbitraria en evaluación podía mutar estados | Corregido: la evaluación persistente usa fecha local; prueba de regresión. |
| Restricción manual podía levantarse automáticamente | Corregido: el evento manual se conserva hasta levantamiento explícito bajo política; prueba de regresión. |
| Parámetro preventivo no generaba alertas | Corregido: alerta preventiva idempotente y resolución; pruebas. |
| Inicializar servidor antes de semilla crea una base no marcada | Documentado en README: inicializar primero; el reset rechaza bases no marcadas. |
| Reglas originales proponían acción humana para toda restricción | Decisión técnica de fase 2: la política aplica y levanta automáticamente restricciones automáticas; manuales requieren intervención humana. Documentada para validación del director. |
| Etiquetas técnicas en alertas e historial | Corregidas en interfaz. |
| Contexto de cliente tras guardar un formulario | Corregido en código: se vuelve a cargar el detalle; validación visual pendiente. |
| Reparto de pagos en promesas generales | Se atribuye al primer compromiso activo elegible; cobertura adicional y validación de política pendientes. |

## Evidencia de pruebas

En Windows, Python 3.14, `.venv\Scripts\python.exe -m pytest -q`: **23 aprobadas, 1 advertencia** (Starlette depreca el uso de `httpx` con TestClient); CI remota no ejecutada. Una prueba de antigüedad falló durante el desarrollo porque la política bloqueó la creación de datos del escenario; QA ajustó la política del fixture y la suite posterior pasó. Se verificaron también `node --check app/static/app.js`, HTTP 200 del HTML y dashboard, y el recorrido HTTP descrito en demo-script. Falta validación visual porque el host del navegador no estuvo disponible. No se probó con datos reales ni se publicó nada.
