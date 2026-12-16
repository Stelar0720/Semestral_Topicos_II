# Evidencia de GitHub — fase 2.5

## Actualización de fase 4

Se crearon los issues [P-001 #21](https://github.com/Stelar0720/Semestral_Topicos_II/issues/21) y [P-002 #20](https://github.com/Stelar0720/Semestral_Topicos_II/issues/20), añadidos al Project con prioridad P1, responsable Developer Agent y estado In Review; siguen abiertos. Rama `fix/COB-008-promesas-fechas` publicada y avances integrados por fast-forward en `develop`: commits `c50bc02` y `87e37a1`. El PR #17 permanece abierto en borrador y se actualizó su descripción; sin checks en la consulta del 14 de diciembre. La visibilidad privada del Project no se modificó.

Consulta posterior del 14 de diciembre: [Tests #49375300051](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49375300051) terminó correctamente en `develop` para `ee11dec`: Python 3.14.10, 38 pruebas aprobadas, una advertencia, 2.46 s. También terminó correctamente la ejecución para `87e37a1`. Las acciones GitHub registraron avisos de deprecación de Node. El estado de commits posteriores debe consultarse por separado.

- Repositorio público: https://github.com/Stelar0720/Semestral_Topicos_II
- Project privado vinculado: https://github.com/users/Stelar0720/projects/5. Vista `Kanban` creada en formato tablero, estados Backlog, Todo, In Progress, In Review y Done; campos Priority, Phase y Responsible configurados.
- Ramas publicadas sin force push: `main`, `develop`, `feature/COB-002-prototipo`, `fix/COB-013-etiquetas-contexto`.
- PR borrador abierto: [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17), `develop` → `main`; sin fusionar ni revisión de GitHub atribuida. Revisión local previa: [review.md](review.md), commit `3dcd0d8`.

## Correspondencia de historias

Los 16 issues se crearon **después** del desarrollo inicial para documentar retrospectivamente el backlog y los pendientes. COB-014 permanece excluido; no se creó un issue para desarrollar esa función.

| Historia | Issue | Estado del Project |
|---|---|---|
| COB-001 | [#15](https://github.com/Stelar0720/Semestral_Topicos_II/issues/15) | Done |
| COB-002 | [#16](https://github.com/Stelar0720/Semestral_Topicos_II/issues/16) | In Review |
| COB-003 | [#1](https://github.com/Stelar0720/Semestral_Topicos_II/issues/1) | In Review |
| COB-004 | [#13](https://github.com/Stelar0720/Semestral_Topicos_II/issues/13) | In Review |
| COB-005 | [#14](https://github.com/Stelar0720/Semestral_Topicos_II/issues/14) | In Review |
| COB-006 | [#6](https://github.com/Stelar0720/Semestral_Topicos_II/issues/6) | In Review |
| COB-007 | [#12](https://github.com/Stelar0720/Semestral_Topicos_II/issues/12) | In Review |
| COB-008 | [#10](https://github.com/Stelar0720/Semestral_Topicos_II/issues/10) | In Review |
| COB-009 | [#2](https://github.com/Stelar0720/Semestral_Topicos_II/issues/2) | In Review |
| COB-010 | [#11](https://github.com/Stelar0720/Semestral_Topicos_II/issues/11) | In Review |
| COB-011 | [#4](https://github.com/Stelar0720/Semestral_Topicos_II/issues/4) | In Review |
| COB-012 | [#5](https://github.com/Stelar0720/Semestral_Topicos_II/issues/5) | In Review |
| COB-013 | [#9](https://github.com/Stelar0720/Semestral_Topicos_II/issues/9) | In Review |
| COB-015 | [#8](https://github.com/Stelar0720/Semestral_Topicos_II/issues/8) | Todo |
| COB-016 | [#3](https://github.com/Stelar0720/Semestral_Topicos_II/issues/3) | Todo |
| COB-017 | [#7](https://github.com/Stelar0720/Semestral_Topicos_II/issues/7) | Todo |

Distribución histórica de fase 2.5: 1 Done, 12 In Review, 3 Todo. En la consulta de fase 3, el issue #15 estaba cerrado y los otros 15 abiertos; no se afirma que todos sigan abiertos. En fase 4 se añadieron #20 y #21. Consultar el Project para estados actuales.

## Commits y participación

`0b8552e` descubrimiento; `846b4b1` arquitectura; `a59f7c7` interfaz; `2a5395a` backend; `ca5a986` pruebas; `3dcd0d8` revisión y documentación; `e038736` correcciones. Los mensajes y `ai-log.md` describen la participación real de agentes. Los metadatos Git de estos commits registran la identidad configurada de Jack García; no significan que él escribiera personalmente cada cambio. No se alteró esa autoría ni se reescribió el historial. Jack definió requisitos, autorizó el desarrollo y solicitó esta organización; sus aprobaciones y validaciones aún pendientes no se presumen realizadas.

## Integración continua

Workflow `Tests`, archivo `.github/workflows/tests.yml`, publicado en `develop`, commit `e038736`; ejecuta `python -m pytest -q` en Python 3.13. Consulta de GitHub: Actions habilitado, `workflows` registrado en la rama predeterminada = 0, lista de ejecuciones vacía y PR sin checks. `main` aún no contiene el workflow, pues la integración está pendiente de autorización. No se declara éxito remoto. En fase 2 se registraron 23 pruebas locales aprobadas y una advertencia; ver `review.md`.

## Revisión previa y limitaciones

Se inspeccionaron los nombres de todos los objetos del historial y se buscaron patrones comunes de claves privadas y tokens sin coincidencias; no se garantiza detección exhaustiva de secretos. `.gitignore` excluye `.venv` y bases SQLite; ninguno figura entre los archivos versionados. La semilla usa datos ficticios y no se encontró código del módulo empresarial vecino entre los archivos del repositorio. El Project es privado aunque el repositorio es público; la visibilidad del Project puede requerir ajuste manual si debe presentarse a terceros.

Pendientes: validación visual y de reglas por Jack, auditoría final, ejecución real de CI, decisión sobre el PR y entrega académica. No se fusionó ningún PR ni se modificó el historial para simular cronología.

## Fase 4.1 — COB-018
Issue [#22](https://github.com/Stelar0720/Semestral_Topicos_II/issues/22), creado durante el desarrollo de esta fase y agregado al Project. PR [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) permanece abierto en borrador hacia main; no hay aprobación humana ni fusión. Consulta del 14-12-2026: Tests completado correctamente en develop, commit 0de8917, [ejecución 49375651735](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49375651735); no representa todavía los cambios de COB-018.

Actualización posterior: commits `ec2d80f` y `53dd68c` publicados en feature y `develop`; issue #22 en In Review, abierto; PR #17 actualizado y en borrador. [CI 49438880769](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49438880769) y [CI 49438874931](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49438874931) pasaron para `53dd68c`; no representan commits posteriores.

## Fase 4.3 — COB-019
Issue [#23](https://github.com/Stelar0720/Semestral_Topicos_II/issues/23) creado durante el trabajo, incorporado al Project como P0, Development, Developer Agent e In Progress. Rama `feature/COB-019-productos-facturas`; PR [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) debe permanecer en borrador y sin fusionar.

Actualización: `7ae5da0`, `a891e87` y `5cb8a8e` publicados e integrados en develop; issue #23 abierto y en In Review. [Actions 49695980070](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49695980070) pasó en develop y [49695974634](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49695974634) en feature para `5cb8a8e`. PR #17 actualizado sin fusionar; comprobaciones para commits posteriores deben consultarse aparte.

## Fase 4.4.1 — observación de COB-019
[Issue #25](https://github.com/Stelar0720/Semestral_Topicos_II/issues/25), creado durante esta corrección y añadido al Project. Rama `fix/COB-019-experiencia-facturas`; commits `002f89d` y `517f2d7`. Revisión independiente local; PR #17 permanece en borrador sin fusionar. Consultar resultados posteriores de Actions.

Integración posterior: fix y develop publicados en `4e27c8f`; [Actions 49699408967](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699408967) en develop y [49699409251](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699409251) en fix terminaron correctamente. Issue #25 en In Review; PR #17 sigue abierto en borrador. Capturas archivadas y revalidación del director pendientes.

## Consulta de estado posterior — 15 de diciembre de 2026
PR [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) abierto en borrador hacia main; develop en `4b39633`. [Actions 49699562731](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699562731) y [49699552840](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699552840) pasaron para ese commit. Issue [#25](https://github.com/Stelar0720/Semestral_Topicos_II/issues/25) abierto. El rediseño azul y sus archivos relacionados estaban sin commit y no incluidos en la CI consultada; consultar PROJECT_STATUS.md para su validación local y pendientes.

## Publicación v1.0.0
PR #17 fusionado en `a142889`; [Actions de main](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49712763044) exitoso; [release](https://github.com/Stelar0720/Semestral_Topicos_II/releases/tag/v1.0.0) publicada y ZIP adjunto. Project ya público en consulta autenticada; sin prueba anónima. #20 y #21 cerrados, 18 issues abiertos y 3 cerrados.
