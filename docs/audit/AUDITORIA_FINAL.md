# Auditoría técnica y académica — fase 3

Fecha 2026-12-13, hora local aproximada 22:23–22:28 (-05:00). Base auditada `develop` b732287. Auditoría de inspección: ningún código funcional ni estado remoto fue modificado.

## Resultado

Prototipo local presente en develop; Uvicorn respondió con SQLite aislada, pytest obtuvo 23 aprobadas y QA verificó el escenario Bosque por API en base temporal. Falta validación visual y aprobación de reglas. Dos riesgos funcionales destacados: selección de cliente al crear promesa y semántica histórica `as_of` (ver P-001/P-002). Hay además pendientes de entrega, CI, diagramas, documentación y empaquetado, detallados en `PENDIENTES.md`.

## Contraste con revisión externa

| Observación | Situación actual |
|---|---|
| 23 pruebas | Confirmadas de nuevo: 23, una advertencia; TEST_RESULTS.txt |
| 7 commits, 4 ramas | Desactualizado: 8 commits observados, 4 ramas locales y 4 remotas; GIT_HISTORY.txt y GIT_BRANCHES.txt |
| ZIP posiblemente desactualizado | Confirmado para `../CobraTo.zip`: 4181 entradas, 3925 `.venv`, sin github-evidence; no se extrajo |
| Backlog/matriz anteriores a GitHub | Parcialmente corregidos; backlog contiene notas históricas y `github-evidence.md` afirma todos abiertos aunque #15 está cerrado |
| Project privado | Confirmado |
| PR borrador, integración pendiente | Confirmado, #17 sin fusión ni revisiones remotas |
| Actions sin ejecuciones | Confirmado al consultar; workflow en develop, sin checks |
| Validación visual, aceptación y diagramas | Siguen pendientes; navegador no disponible |

## Arquitectura y seguridad

Original histórica `git show 0b8552e:specs/architecture.md`: FastAPI/SQLite y capas propuestas con Jinja2, Bootstrap, Chart.js, Alembic e IA opcional. Real: HTML/CSS/JS → FastAPI → servicios → SQLAlchemy/SQLite; sin dependencias Odoo o IA de producto observadas. No hay diagramas gráficos original/final en repositorio. Reviewer no encontró coincidencias de patrones comunes de secretos en app ni archivos de código idénticos al original por SHA-256; revisión no exhaustiva. `.venv` y bases se excluyen de Git. No hay autenticación por diseño, solo demo local.

## Alcance y limitaciones

Se consultó el instructivo PDF, GitHub y código; ver matriz y evidencias por archivo. No se ejecutó navegador ni instalación limpia, no se obtuvo cobertura numérica, no se inspeccionó la totalidad de datos externos ni se demuestra ausencia absoluta de secretos o adaptación parcial de código. La consulta de corte histórico es una ambigüedad y requiere decisión, no una regla aprobada que pueda darse por infringida. Las prioridades y criterios de resolución se presentan en PENDIENTES.md; la fase 4 requiere aprobación de Jack.
