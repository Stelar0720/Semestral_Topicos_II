# AI Development Log

## 2026-12-13–14 — fase 4, correcciones y validación
- Participantes: Jack García, director; coordinador Codex y agentes reales Developer, QA, Reviewer y Architect, con modelo heredado GPT-6 según entorno. Jack autorizó la fase 4 y la política inicial; no se atribuye aceptación ni autorización para fusionar.
- Instrucción: corregir P-001/P-002, evitar doble atribución, validar política y demo, preparar diagramas, documentación, GitHub y candidato de entrega sin ampliar alcance.
- Archivos: app/main.py, models.py, services.py y static/app.js; tests; requirements-lock.txt; specs, documentación y diagramas; ver commits y PROJECT_STATUS. Reviewer detectó discrepancia de levantamiento 30/0; Developer ajustó el valor inicial a 29 conservando valores existentes y QA añadió regresiones.
- Resultado: formulario contextual de promesa y rechazo público de fechas no actuales; un pago se imputa a una sola promesa elegible. Architect creó PNG/SVG/Draw.io y formulario humano sin marcar. El diagrama original no se localizó y se solicitó a Jack.
- Validación: QA, 38 aprobadas y una advertencia; instalación nueva de Python 3.14, pip check y 38 aprobadas; prueba de persistencia/reinicio/reset; navegador con Bosque y copia temporal. Se observaron $3,800 → $3,700 → $0 y levantamiento, sin errores JS registrados. Detalle: docs/phase4/VALIDACION.md.
- Errores y limitaciones: primer intento de instalación falló por red del sandbox; segundo encontró permisos del directorio compartido de pytest; repetición con temporal propio pasó. Una verificación posterior tuvo advertencia adicional de caché. La visualización no sustituye la aceptación humana; CI remoto sin resultado conocido.
- Git/decisiones: rama fix/COB-008-promesas-fechas, commit funcional c50bc02; issues P-001 #21 y P-002 #20 creados para trazabilidad. PR #17 no fusionado; Project conserva visibilidad privada. Próximo paso: Jack revisa formulario, diagrama original y autorización de integración.
- Seguimiento del 14 de diciembre: `87e37a1` documenta arquitectura y pruebas; los commits se publicaron en la rama fix y se integraron por fast-forward en develop. Issues #20/#21 actualizados y puestos en In Review; descripción del PR #17 actualizada, sin fusión. El candidato ZIP se prepara en la carpeta Semestral y debe revisarse antes de la entrega.
- GitHub Actions: ejecución 49375300051 completada con éxito para `ee11dec` en develop; 38 aprobadas, una advertencia, 2.46 s. Actions también informó deprecaciones de Node. Consultar checks de commits posteriores; no se fusionó el PR.

## 2026-12-13 — verificación de ramas y publicación de auditoría
- Participantes: Jack García y asistente principal Codex (GPT-6 según instrucciones del entorno). Objetivo e instrucción: verificar avisos «Compare & pull request» de COB-002/COB-013 y actualizar GitHub con la auditoría ya realizada.
- Archivos examinados: historial y ramas Git, AGENTS.md, PROJECT_STATUS.md y docs/audit/. Se actualizan este registro y PROJECT_STATUS.md; se prepara la publicación documental de fase 3.
- Resultado de consulta GitHub: contra develop, COB-002 y COB-013 tienen cero commits por delante; están respectivamente dos y uno detrás de b732287. PR #17 develop → main abierto en borrador; no se crean PR duplicados ni se fusiona.
- Validación: comparación remota GitHub y listado de PR/ramas, búsqueda de patrones comunes de secretos en documentos; sin coincidencias, búsqueda no exhaustiva. Pruebas funcionales no repetidas por ser cambios documentales; resultados de fase 3 se conservan abajo.
- Decisión humana: Jack solicitó actualizar GitHub; no autorizó fusión ni correcciones de fase 4. Próximo paso: publicar documentación en develop y confirmar el estado remoto.

## 2026-12-13 — fase 3, auditoría técnica y académica
- Participantes: Jack García, director; asistente principal Codex (GPT-6 según instrucciones del entorno); QA Agent, Reviewer Agent y Architect Agent independientes, con modelo heredado. Jack solicitó auditoría y documento maestro; no autorizó fase 4.
- Objetivo e instrucción: inspeccionar, probar con datos ficticios aislados y documentar hallazgos sin corregir código ni cambiar estados remotos. Crear `PROJECT_STATUS.md` y protocolo obligatorio en `AGENTS.md`.
- Archivos inspeccionados: README, AGENTS, specs, docs, skills, app, tests, Git, Project, issues, PR, Actions e instructivo PDF. Archivos creados: `docs/audit/` y `PROJECT_STATUS.md`; modificados: este registro y AGENTS. Sin modificación funcional.
- Resultado: QA verificó suite y escenario Bosque en SQLite aislada; Reviewer revisó seguridad, lógica y reproducción de corte histórico; Architect contrastó arquitectura e instructivo; principal consolidó GitHub y evidencia académica.
- Validación: `develop` b732287; Python 3.14.3; pytest 23 aprobadas, cero fallidas/omitidas, una advertencia, 3.45 s, salida 0; cobertura no instalada. Uvicorn arrancó con SQLite temporal y respondió HTTP 200. Escenario Bosque aislado terminó con salida 0; primera ejecución falló solo en limpieza de SQLite y se repitió cerrando conexiones.
- Limitaciones: host de navegador inaccesible; no hay validación visual. No se probó instalación limpia. Búsqueda de secretos/copia no exhaustiva. Sin cambios de GitHub; CI sin ejecuciones.
- Decisiones humanas: autorización de auditoría y protocolo, no aprobación de reglas, integración de PR ni fase 4. Próximo paso: Jack revisa hallazgos y decide correcciones.

## 2026-12-13 — fase 2.5, organización de GitHub
- Participantes: Jack García, director; asistente principal Codex (GPT-6 según instrucciones del entorno). Sin nuevas intervenciones de agentes independientes en esta fase.
- Objetivo e instrucción: vincular el repositorio proporcionado, publicar ramas existentes, crear Project, issues, etiquetas y PR de revisión; sin funciones nuevas ni fusión.
- Archivos analizados: README, AGENTS, CHANGELOG, specs, backlog, log, revisión, workflow, `.gitignore` e historial Git. Archivos actualizados: README, backlog, log, matriz, revisión y `github-evidence.md`.
- Resultado: repositorio público vinculado; cuatro ramas publicadas; Project privado 5 con vista Kanban, campos y 16 issues retrospectivos; PR borrador 17. Commits originales se conservaron.
- Validación: cuenta autenticada y permisos administrativos verificados; listado de objetos históricos, búsqueda de patrones comunes de secretos, exclusiones de base y entorno virtual, campos del Project y estado de Actions. No se ejecutaron pruebas nuevas en esta fase; constan 23 aprobadas localmente en fase 2.
- Errores y correcciones: una mutación masiva de campos excedió el límite de recursos de GitHub; seis asignaciones restantes se completaron en una segunda operación y se verificó el tablero. GitHub no lista ejecuciones ni workflow en la rama predeterminada; pendiente de integración autorizada.
- Decisiones humanas: Jack proporcionó la URL y autorizó publicación y organización, sin autorizar fusión de PR. Los metadatos Git existentes usan la identidad configurada de Jack; las contribuciones de agentes se documentan sin reescribir autoría.
- Próximo paso: auditoría final, verificación visual, revisión del PR y decisión del director.

## 2026-12-13 — descubrimiento y preparación
- Participantes: Jack García, director (solicitud y requisitos); asistente principal Codex; agentes independientes Analyst, Architect y Reviewer lanzados en esta sesión. Modelo de la sesión: GPT-6 según instrucciones del entorno; identidad/versiones específicas de los agentes no expuestas, heredaron modelo del principal. Developer y QA son roles previstos, no agentes ejecutados en esta fase.
- Objetivo: auditar referencia y preparar especificaciones y backlog sin desarrollar aplicación.
- Instrucción: solicitud del usuario «Proyecto Final – Tópicos Especiales II», tareas 1–9 y restricciones; incluye explícitamente emplear agentes reales y detenerse antes de desarrollo.
- Archivos analizados: estructura y código de `../cobros` (manifiesto, modelos, vistas, controladores, cron, pruebas, README y AGENTS); sin copiar datos empresariales. Archivos modificados: documentación dentro de la carpeta del proyecto (ahora `CobraTo`), enumerada en README y directorios specs/docs/skills.
- Resultado: auditoría estática, matriz, propuestas de alcance/arquitectura/reglas/API/datos, backlog y escenarios. Analyst revisó modelos y reglas; Architect revisó estructura, vistas, controladores y dependencias; Reviewer revisó Git y pruebas. Sus conclusiones fueron sintetizadas por el asistente principal.
- Validación: cotejo estático de rutas y código, inventario de los 18 archivos y raíz del repositorio Git independiente; sin commits ni remoto. Ninguna prueba de Odoo ni aplicación fue ejecutada.
- Limitaciones: sin ejecución funcional del original, sin inspección de datos operativos; algunas reglas y la cobertura efectiva requieren validación. Sin dependencias ni integraciones instaladas. Git detectó propiedad distinta por el sandbox; las comprobaciones se realizaron con `safe.directory` limitado al comando, sin cambiar configuración global.
- Decisiones humanas: requisitos mínimos e independencia indicados en la solicitud; arquitectura, reglas propuestas y alcance detallado no aprobados todavía. No atribuir a Jack aprobación futura.
- Próximo paso: revisión y aprobación de Jack antes de crear funcionalidad.

## 2026-12-13 — cambio de nombre
- Participante: Jack García, director; asistente principal Codex, modelo GPT-6 según las instrucciones del entorno.
- Objetivo: actualizar el nombre del proyecto y sus reportes.
- Instrucción: «decidi renombrar el proyecto a CobraTo, haz ese cambio en archivo y reportes».
- Archivos analizados o modificados: README, CHANGELOG, este registro, reportes de descubrimiento, backlog y demostración, y cuatro guías de skills; se revisaron las referencias al nombre en la documentación.
- Resultado: nombre actualizado a CobraTo e identificadores de skills actualizados. En ese momento la carpeta todavía conservaba su nombre anterior.
- Validación: búsqueda textual de referencias al nombre anterior; las restantes corresponden a la ruta local o al registro histórico.
- Errores o limitaciones: cambio documental; no se ejecutaron pruebas funcionales.
- Decisiones humanas: Jack decidió el nombre CobraTo; no se infiere aprobación del alcance o la arquitectura.
- Próximo paso: esperar aprobación antes de desarrollar la aplicación.

## 2026-12-13 — fase 2 autorizada e implementación
- Participantes: Jack García (director); asistente principal Codex; Architect, Developer, QA y Reviewer independientes. Modelo GPT-6 según instrucciones del entorno; los agentes heredaron el modelo, sin versión independiente expuesta.
- Objetivo e instrucción: desarrollar prototipo funcional local por incrementos, ejecutar pruebas y revisión, y excluir chatbots, LLM y MCP del producto. Jack autorizó explícitamente el desarrollo y la tecnología inicial; los detalles no definidos se documentan como propuestas técnicas.
- Archivos: `app/`, `tests/`, `.github/workflows/`, `requirements.txt`, README, specs, backlog, demo, revisión, changelog y este registro. El módulo vecino solo se consultó en la fase anterior.
- Resultado: Architect actualizó especificaciones; Developer implementó API, dominio y semilla; el principal implementó interfaz y coordinó Git; QA diseñó y ejecutó pruebas y CI; Reviewer examinó independientemente código y correcciones. Herramientas MCP del entorno se emplearon para coordinación y revisión de interfaz; el host de navegador no estaba disponible. No hay MCP dentro de CobraTo.
- Validación: 23 pruebas locales aprobadas con una advertencia de Starlette; comprobación sintáctica JS; servidor local HTTP 200 y recorrido de cartera, alerta, promesa, pagos, indicadores y levantamiento verificado por HTTP. Datos demo restaurados. Workflow remoto no ejecutado; interfaz visual pendiente de revisión en navegador.
- Errores y correcciones: prueba de antigüedad inicialmente afectada por política del fixture; corregida. Reviewer detectó fecha arbitraria, restricciones manuales y alertas preventivas; Developer corrigió y QA agregó regresiones. Inicialización requiere semilla antes del servidor; documentado.
- Decisiones humanas: autorización de implementación y exclusión de IA/MCP del producto. Reglas automáticas de política, moneda única y otros detalles son propuestas técnicas sujetas a validación del director.
- Próximo paso: revisión visual y aceptación de Jack, validar reglas de crédito y ensayar la presentación.

## 2026-12-13 — nombre oficial de carpeta y rutas
- Participante: Jack García, director; asistente principal Codex, modelo GPT-6 según las instrucciones del entorno.
- Objetivo e instrucción: aplicar CobraTo como nombre oficial también a la carpeta y las direcciones, conforme a la solicitud de Jack.
- Archivos y ubicación: carpeta del proyecto renombrada a `CobraTo`; actualizados README, descubrimiento, CHANGELOG y este registro.
- Resultado: rutas documentadas acordes con el nombre oficial; el módulo original vecino permanece intacto.
- Validación: búsqueda de referencias anteriores y comprobación de la raíz y estado del repositorio local tras el cambio.
- Errores o limitaciones: no se realizaron pruebas funcionales; el cambio se limita a nombres y documentación.
- Decisión humana: CobraTo es el nombre oficial del proyecto y de su carpeta.
- Próximo paso: esperar aprobación antes de desarrollar la aplicación.

## 2026-12-14 — fase 4.1, COB-018
- Participantes reales: Jack García (instrucciones y autorización), agente principal, Architect Agent, Developer Agent, QA Agent y Reviewer Agent; modelo GPT-6 heredado según entorno.
- Objetivo e instrucción: control de restricción por saldo vencido y antigüedad, políticas y datos ficticios; conservar restricciones manuales y evidencia.
- Archivos: app/, tests/, specs/, README, CHANGELOG y documentación de trazabilidad.
- Resultado: implementación y revisión independiente; QA detectó que seed aceptaba un archivo vacío sin marca y Developer corrigió la guardia; pruebas finales registradas en PROJECT_STATUS.
- Validación: instalación limpia fijada, pip check y 57 aprobadas, 1 omitida y 1 advertencia antes de la última corrección; navegador verificó Horizonte y pago parcial. Resultados posteriores deben leerse por separado.
- Limitaciones: prueba de enlaces simbólicos omitida por privilegios de Windows; aceptación humana pendiente.
- Decisión humana: fase 4.1 autorizada por Jack; no se atribuye aceptación final. Próximo paso: validación final y revisión del PR.

Resultado final QA: 59 aprobadas, una omitida, una advertencia, 9.10 s, salida 0. Reviewer inspeccionó independientemente la guardia final. `ec2d80f` y `53dd68c` publicados e integrados en develop; [Actions 49438880769](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49438880769) pasó en `53dd68c`. Issue #22 quedó en revisión, PR #17 sigue borrador.

## 2026-12-15 — fase 4.3, COB-019
- Director Jack García autorizó catálogo y facturas detalladas como última ampliación y confirmó cantidades enteras.
- Participantes reales: Architect Agent definió modelo, API y documentación; Developer Agent implementó backend, semilla y corrección de defaults SQLite; QA Agent creó y ejecutó regresiones; Reviewer Agent detectó codificación alterada, validación insuficiente y carrera de escritura y revisó las correcciones; coordinador implementó interfaz y ejecutó prueba en navegador. Modelo heredado del entorno, identidad concreta no verificada.
- Instrucción: catálogo archivado, facturas manuales o con líneas, ITBMS simplificado, dos inicializaciones y preservación de cobros. Archivos: app/, tests/, specs/, README, CHANGELOG y docs de trazabilidad.
- Resultado: se reparó codificación, alternancia de formulario, validación estricta, bloqueo de escritura y defaults de SQL tras hallazgos. QA inicial detectó 14 fallos, corregidos; ejecución posterior: 73 aprobadas, una omitida y una advertencia, 10.21 s, salida 0. Ver PROJECT_STATUS para ejecución final posterior.
- Validación visual: base aislada vacía, cliente, bien y servicio; subtotal 950, impuesto 66.50, total 1016.50, pago 100 y cartera 916.50; factura manual también registrada. No constituye aceptación humana.
- Límites: symlink omitido por Windows y advertencia Starlette/httpx; no hay migración automática; backup antes de reset demo marcado. Próximo paso: revisión de Jack.

Ejecución final QA: 78 aprobadas, una omitida, una advertencia, 10.51 s, salida 0. Una ejecución intermedia tuvo 77 errores de preparación al borrarse concurrentemente su carpeta temporal; se repitió en una ruta independiente. Reviewer confirmó correcciones; no ejecutó prueba de concurrencia real.

Se integró y publicó COB-019 en develop hasta `5cb8a8e`, con CI [49695980070](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49695980070) exitosa. Issue #23 en revisión, PR #17 en borrador.

## Inicio local para aceptación — 2026-12-15
Jack solicitó ejecutar CobraTo tras un error al invocar el entorno desde otra carpeta. El coordinador inicializó una base ficticia nueva `acceptance_demo_20261215.db` y arrancó Uvicorn en localhost:8000 sin restaurar la base preexistente. Verificación: HTTP 200, seis clientes ficticios, cartera 2.150.000 centavos. No se ejecutaron pruebas automatizadas nuevas ni se registró aceptación humana. Próximo paso: pruebas personales de Jack.

## 2026-12-15 — fase 4.4.1, observación de Jack
Jack solicitó y autorizó reorganizar la experiencia de facturas tras sus pruebas personales; esta observación no constituye aceptación final. Developer Agent modificó app/static/app.js y style.css; QA Agent incorporó regresión y ajustó los simuladores existentes; Reviewer Agent revisó independientemente y detectó riesgos de descarte y de refresco tras guardar; Developer los corrigió. El coordinador integró y validó en navegador aislado. Modelo de agentes no verificado.
QA: `.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider --basetemp <temporal>`: 79 aprobadas, 1 omitida, 1 advertencia, 10.68 s, salida 0. Dos fallos anteriores provenían de simuladores sin `window.addEventListener`; corregidos sin eliminar pruebas. Omisión por permisos de enlaces simbólicos, advertencia Starlette/httpx.
Navegador: listado, formulario independiente, líneas, factura histórica sin líneas, registro y pago; total USD 1,016.50, pago USD 100 y saldo USD 916.50, con base temporal ficticia. Las capturas reales se tomaron durante la sesión; su exportación a archivos locales quedó pendiente por limitación de la herramienta. Revalidación del director pendiente.

Integración: rama fix y develop publicados en `4e27c8f`; CI [49699408967](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699408967) exitosa para ese commit. Issue #25 en revisión; PR #17 sin fusionar.

## 2026-12-15 — prueba local de UI Skills
El usuario solicitó incorporar `ui-skills` en CobraTo para probarlo. El agente principal copió las seis guías y la licencia MIT del paquete npm `ui-skills` 0.2.4, añadió instrucciones de uso y las vinculó desde AGENTS.md. Sin cambios funcionales ni participación de otros agentes; la incorporación queda pendiente de commit y no implica aceptación del producto.

## 2026-12-15 — propuesta de rediseño azul
El usuario solicitó revisar CobraTo y proponer un diseño inspirado en Odoo con identidad propia y color `#0f2c5a`. El agente principal revisó el código de navegación, estilos y pantallas, y elaboró `docs/propuesta-diseno-azul.md` y una maqueta HTML estática con datos ficticios. Se consultaron las guías de diseño solicitadas y las guías locales de interfaz y accesibilidad. Se analizó el HTML con Python y `git diff --check` terminó sin errores; no se realizó revisión en navegador, auditoría de accesibilidad ni pruebas de aplicación. No hubo otros agentes ni cambios funcionales; propuesta pendiente de validación humana.

## 2026-12-15 — implementación del rediseño azul
El usuario aprobó la propuesta y solicitó aplicarla a todo CobraTo. El agente principal actualizó estilos compartidos, navegación y estados de foco, errores de diálogos, textos de actualización y organización de políticas. Se adaptaron dos simuladores de pruebas al nuevo arranque. Sin otros agentes, publicación ni aceptación final. La suite final terminó con 79 aprobadas, 1 omitida y 1 advertencia en 11,76 s; `node --check` y `git diff --check` pasaron. Fallos iniciales de dos simuladores se corrigieron. Navegador integrado no disponible; revisión visual, móvil y auditoría de accesibilidad pendientes. Los estados de filtros sin resultados propuestos aún no se implementaron.

## 2026-12-15 — recarga del diseño azul
El usuario informó que seguía viendo el diseño anterior. El agente observó el resumen verde en Brave, versionó las referencias a CSS y JS y recargó sin caché; el resumen apareció azul. HTTP confirmó la referencia versionada y CSS 200; `git diff --check` pasó. No se verificaron visualmente los demás módulos ni móvil. No se alteraron datos ni se atribuye aceptación humana.

## Fase 4.5 — cierre solicitado
Jack confirmó pruebas personales y autorizó el cierre y publicación. El coordinador ejecutó pytest dirigido a tests: 79 aprobadas, 1 omitida y 1 advertencia en 13.40 s, salida 0; la ejecución genérica previa se detuvo con cuatro errores de permisos en carpetas temporales ajenas. pip check y node --check pasaron. Inicio limpio, endpoints, persistencia y demo Bosque/Horizonte se comprobaron con bases temporales aisladas. Reviewer revisó políticas e historial por patrones, sin certificar ausencia absoluta de datos sensibles; alcance y resultados adicionales figuran en PROJECT_STATUS. No se alteró la base de aceptación.

Publicación: PR #17 fusionado en a142889; CI main 49712763044 exitosa; release v1.0.0 creada con ZIP 311024 bytes SHA-256 edba496036ebbab9ad66f4edf3c08120cea95074b8ec30f289a092fc12b1f501. Instalación limpia desde ZIP y suite 79 aprobadas, una omitida y una advertencia, 13.45 s, salida 0. Issues #20 y #21 cerrados con evidencia; no se cerraron los demás. Esta anotación es posterior al tag y no forma parte del ZIP etiquetado.

## Identidad visual — 2026-12-16
Jack proporcionó el logo y favicon y solicitó incorporarlos en main. El coordinador integró los PNG en la navegación y el enlace de icono. Verificación visual aislada del logo y de la referencia del favicon; SQLite en memoria no cargó indicadores por aislamiento entre conexiones. No se alteraron datos ni se ejecutó la suite funcional.

## Actualización del logo — 2026-12-16
Jack solicitó sustituir el logo por su imagen blanca. El coordinador actualizó la referencia y el fondo de la marca; validó visualmente la interfaz con base temporal vacía. No se cambiaron reglas de negocio ni el favicon.

## Favicon actualizado — 2026-12-16
Jack proporcionó el icono de factura con flecha y solicitó utilizarlo como favicon. El coordinador incorporó el PNG original y actualizó el enlace HTML; verificó la firma PNG y la referencia. Sin cambios funcionales.

## Ajuste del favicon — 2026-12-16
Jack señaló que el favicon era demasiado pequeño en la pestaña. El coordinador creó un contenedor SVG con encuadre ajustado alrededor de la imagen original; XML validado y referencia HTML actualizada. Pendiente de comprobación visual del resultado en Brave.
