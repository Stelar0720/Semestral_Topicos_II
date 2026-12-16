# CobraTo — documento maestro de seguimiento

**Favicon, 2026-12-16:** Jack observó que el icono se veía pequeño en la pestaña. Se creó un encuadre SVG que reduce el margen del PNG proporcionado, y se actualizó la referencia. El SVG se validó sintácticamente; su apariencia en la pestaña de Brave queda pendiente de verificación. Cambio local al registrar esta nota.

**Favicon actualizado, 2026-12-16:** Jack proporcionó el icono de factura con flecha para sustituir el favicon. Se agregó como PNG y se actualizó la referencia HTML; se comprobó la firma del archivo. Estado al registrar esta nota: cambio local pendiente de commit y publicación.

**Logo blanco, 2026-12-16:** Jack proporcionó una nueva imagen para sustituir el logo lateral; se integró sin fondo blanco y se verificó visualmente con una base temporal vacía. El favicon se conserva. Cambio local pendiente de commit y publicación.

**Consulta de datos en main:** `develop` es ancestro de `main` local (`1109ca2`). `app/seed.py` contiene los escenarios ficticios de Bosque Digital y Horizonte, productos y facturas; las pruebas están versionadas, pero no hay bases SQLite en el árbol Git. Una base nueva arranca sin datos comerciales y la demo se carga explícitamente. Las transacciones de bases locales aisladas no se incorporan automáticamente a Git ni a otra base. Consulta documental local, sin modificar datos.

**Identidad visual, 2026-12-16:** Jack proporcionó el logo y favicon para la aplicación en main. Se añadieron los archivos PNG y se integraron en la navegación y pestaña; el logo y la referencia del favicon se comprobaron en navegador aislado. La ejecución de prueba con SQLite en memoria no cargó el dashboard por aislamiento entre conexiones; esta prueba solo verifica la identidad visual. Cambios pendientes de commit y publicación al momento de esta anotación.

**Captura PNG:** se guardó una captura del dashboard desde la ventana local de CobraTo como `../CobraTo-dashboard.png` usando Paint. Se utilizó la instancia local existente; no se modificaron sus datos. Las demás imágenes siguen pendientes.

**Intento de exportación de capturas:** se volvió a abrir la copia aislada de develop con datos ficticios y se obtuvo una captura del dashboard. La política de seguridad del navegador bloqueó la ruta de exportación intentada; no se generaron archivos PNG. Sin cambios de aplicación ni datos personales.

**Capturas para reporte, 2026-12-16:** se ejecutó una copia aislada de `develop` (`ae81cdc`) con datos ficticios y se capturaron en navegador las pantallas de resumen, clientes, productos, facturas, formulario y alertas. Las imágenes se mostraron durante la intervención, pero no se exportaron a archivos locales. La base personal no se utilizó. Esta anotación queda pendiente de commit.

## Estado posterior a publicación — v1.0.0

El director confirmó pruebas personales y autorizó cierre, integración y publicación; esto no certifica cada casilla del formulario. PR [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) fusionado en `main` mediante commit `a142889d39e495bd176425e52057e56ac55eab8b`; [Actions 49712763044](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49712763044) pasó para ese commit. [Release v1.0.0](https://github.com/Stelar0720/Semestral_Topicos_II/releases/tag/v1.0.0) y tag apuntan a ese commit. El [Project](https://github.com/users/Stelar0720/projects/5) ya era público al consultarse; comprobación anónima no realizada. Issues: 3 cerrados y 18 abiertos; #20 y #21 cerrados en esta fase, los restantes se conservan para revisión de evidencia y pendientes.

ZIP `../CobraTo_v1.0.0_Final.zip`, 311024 bytes, SHA-256 `edba496036ebbab9ad66f4edf3c08120cea95074b8ec30f289a092fc12b1f501`, adjunto a la release; corresponde al commit etiquetado. Instalación desde ZIP en entorno limpio: pip check correcto, inicio HTTP 200 y dashboard cero, pytest 79 aprobadas, 1 omitida y 1 advertencia, 13.45 s, salida 0. Esta sección se agregó después del tag y no figura dentro del ZIP; el documento de ese paquete refleja el estado anterior a la publicación.

Pendientes: capturas finales, verificación móvil, archivo gráfico original del profesor, revisión detallada de issues restantes, comprobación pública anónima del Project, presentación y entrega. El instructivo original no se reextrajo en esta intervención; matriz basada en auditoría previa. El barrido de secretos e historial fue limitado. No se declara cumplimiento académico total ni sustentación completada.

## Cierre técnico 4.5 — en curso

Jack confirmó haber realizado pruebas y aceptación inicial, validado facturación y ajustes visuales, y autorizó integrar PR #17 y publicar v1.0.0. Ello no acredita cada casilla ni dispositivos específicos; formulario histórico conservado. El rediseño azul quedó consolidado localmente en `85a394c` y sus guías y registro en `92d4f64`. Integración y release aún no verificadas al escribir esta sección.

Python 3.14.3 en Windows: `python -m pytest tests -q -p no:cacheprovider --basetemp <temporal>`: 79 aprobadas, 1 omitida (symlink), 1 advertencia Starlette/httpx, 13.40 s, salida 0. La ejecución genérica previa falló al recoger cuatro carpetas temporales locales inaccesibles; no se borraron. `pip check`, `node --check`, `git diff --check`, inicialización limpia, endpoints, persistencia y semilla ficticia aislada con Bosque y Horizonte verificados. La prueba fue sobre código equivalente al commit `85a394c` con documentación pendiente. Las capturas finales y validación móvil no han sido verificadas.

El Project fue consultado como público; no se cambió su visibilidad durante esta intervención. Falta revisión exhaustiva de contenido histórico antes de concluir ausencia de datos sensibles. PR #17 estaba abierto en borrador; ninguna publicación v1.0.0 ha sido comprobada todavía. La presentación y entrega siguen pendientes.

**Estado de GitHub verificado:** `develop` y el PR [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) apuntaban a `4b39633` en la consulta del 15 de diciembre; PR abierto en borrador, sin fusión. [GitHub Actions 49699562731](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699562731) terminó correctamente para ese commit. El rediseño azul, sus pruebas, las guías de interfaz, la propuesta y las entradas recientes de `docs/ai-log.md` siguen siendo cambios locales sin commit; no están incluidos en ese resultado de CI. La aceptación humana y la validación móvil permanecen pendientes. Esta actualización del estado documenta esos cambios sin publicarlos como implementación.

## Recarga de identidad visual — 2026-12-15

Tras el reporte del usuario, se observó en Brave la interfaz verde anterior y se recargó sin caché; el resumen mostró la barra y los indicadores azules. Se versionaron las rutas CSS y JS en `app/static/index.html` para facilitar su actualización. El servidor devolvió el HTML versionado y CSS con HTTP 200; `git diff --check` pasó. La comprobación visual cubrió el resumen en escritorio, no todos los módulos ni móvil. Cambios locales pendientes de commit y aceptación.

## Rediseño visual azul — 2026-12-15

El usuario aprobó aplicar la propuesta azul en CobraTo. Se actualizó el sistema visual compartido de los ocho módulos, navegación activa y móvil, foco, diálogos y agrupación de políticas; se retiró la afirmación de información en vivo. Errores de guardado se muestran dentro del diálogo. Se conservaron las operaciones y reglas existentes. Código, propuesta y registro de IA locales pendientes de commit; sin publicación ni aceptación final. La maqueta anterior sigue siendo referencia, no evidencia de prueba visual. La propuesta de mensajes de filtros sin resultados y una auditoría completa de accesibilidad siguen pendientes.

Validación local final: `node --check app/static/app.js`, `git diff --check` y pytest: 79 aprobadas, 1 omitida, 1 advertencia Starlette/httpx, 11,76 s. Dos pruebas inicialmente fallaron por simuladores acoplados al arranque previo; se ajustaron y pasaron. El navegador integrado no estuvo disponible; no se verificaron visualmente ni en móvil las pantallas rediseñadas.

## Propuesta visual azul — 2026-12-15

Por solicitud del usuario se revisó el código de la interfaz y se prepararon `docs/propuesta-diseno-azul.md` y una maqueta estática `docs/propuesta-diseno-azul.html`, con base `#0f2c5a`. Se cubren los ocho módulos, flujos, accesibilidad y fases sugeridas. El HTML se analizó con Python y `git diff --check` no reportó errores; no se probó en navegador ni se verificó accesibilidad. Son cambios locales pendientes de commit, sin cambios funcionales ni publicación o aceptación de la propuesta. Se conserva pendiente la aceptación del producto.

## Prueba de UI Skills — 2026-12-15

Se incorporaron las seis guías locales de `ui-skills` 0.2.4 y su licencia MIT en `skills/ui-skills/`, a solicitud del usuario para probarlas en CobraTo. Son instrucciones para futuras tareas de interfaz, sin cambios funcionales. Cambios locales pendientes de commit; no se verificó publicación ni CI para esta incorporación. La aceptación humana del producto sigue pendiente.

## Estado vigente — fase 4.4.1, 2026-12-15

**GitHub:** commits `002f89d`, `517f2d7` y `4e27c8f` publicados en la rama de corrección e integrados por avance rápido en `develop`. [Actions 49699408967](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699408967) pasó en develop y [49699409251](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49699409251) en la rama de corrección para `4e27c8f`; no representan commits documentales posteriores. Issue #25 en In Review; PR #17 actualizado y en borrador. El candidato `../CobraTo_Release_Candidate_v4.zip` no es entrega final y conserva pendiente la exportación de capturas y revalidación de Jack.

Jack solicitó y autorizó una corrección de experiencia tras probar CobraTo. Facturas ahora dispone de listado con búsqueda y filtro, formulario independiente con líneas e ITBMS, advertencia de descarte, detalle histórico y registro de pagos sin salir del documento. La creación por interfaz exige productos; la API conserva compatibilidad con facturas manuales históricas. No hay borradores persistentes. Revalidación y aceptación final de Jack pendientes.

Issue [#25](https://github.com/Stelar0720/Semestral_Topicos_II/issues/25), rama `fix/COB-019-experiencia-facturas`; commits `002f89d` (interfaz) y `517f2d7` (pruebas). Reviewer revisó independientemente; Developer corrigió advertencia al cerrar y tratamiento de errores posteriores al registro. QA: 79 aprobadas, 1 omitida, 1 advertencia, 10.68 s, salida 0; dos fallas anteriores de simuladores fueron corregidas. Validación visual con datos aislados: total USD 1,016.50, pago USD 100, saldo USD 916.50; factura histórica sin líneas consultada. La exportación de las cinco capturas solicitadas a archivos locales permanece pendiente; no se afirma evidencia archivada.

Participaron Developer, QA, Reviewer y coordinador; detalle en `docs/ai-log.md`. Se conserva la base de aceptación de Jack. PR #17 sigue en borrador; falta revalidación humana e integración en main autorizada expresamente. El estado remoto y la CI posteriores deben verificarse por separado.

## Instantánea histórica — fase 4.3, 2026-12-15 (Panamá)

**Inicio para aceptación:** a solicitud de Jack se inició Uvicorn en `http://127.0.0.1:8000`, con una nueva base ficticia `acceptance_demo_20261215.db` independiente de la base preexistente. Verificado HTTP 200, seis clientes ficticios y cartera de 2.150.000 centavos. No se realizó aceptación humana. La nota y la entrada correspondiente del AI log se incorporaron durante fase 4.4.1.


**Integración y CI:** los commits `7ae5da0`, `a891e87` y `5cb8a8e` se integraron por avance rápido y se publicaron en `develop` y la rama feature. [Actions 49695980070](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49695980070) pasó para `5cb8a8e` en develop; [49695974634](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49695974634) pasó en feature. El issue #23 quedó abierto en In Review y PR #17 actualizado, abierto y en borrador. CI referida corresponde a ese commit, no a documentación posterior. El paquete candidato es `../CobraTo_Release_Candidate_v3.zip`; no implica aceptación ni entrega definitiva.

Jack autorizó como última ampliación el catálogo y facturas detalladas, y confirmó cantidades enteras. COB-019 [issue #23](https://github.com/Stelar0720/Semestral_Topicos_II/issues/23), rama `feature/COB-019-productos-facturas`: código `7ae5da0`, pruebas `a891e87`; consultar Git para commits y publicación posteriores. Se mantiene PR #17 en borrador, sin fusión ni aceptación de Jack. Las secciones anteriores se preservan como historia.

Se añadieron entidades Product e InvoiceLine, menú Productos, búsqueda, filtros, edición, archivado/reactivación, selección de líneas, consulta histórica y facturas manuales compatibles. API: `/api/products`, `/api/products/{id}`, POST `/api/invoices` y GET `/api/invoices/{id}`; ver `specs/api.md`. Las líneas conservan descripción, cantidad entera, precio e importe de creación; no alteran el catálogo. ITBMS académico 0/7%, sobre subtotal en centavos; mitad de centavo redondea hacia arriba. Se conserva motor de cobros y control de crédito; SQLite reserva bloqueo de escritura antes de leer el estado.

Inicio limpio: ejecutar servidor con una ruta SQLite nueva crea tablas, marcador y políticas, sin datos comerciales; el dashboard comienza en cero. Demo: con `demo.db` inexistente ejecutar `.\.venv\Scripts\python.exe -m app.seed`. Para una demo marcada existente, detener servidor, respaldar lo necesario y ejecutar explícitamente `python -m app.seed --reset`; elimina sus cambios. `seed` solo actúa sobre `demo.db`, nunca sobre la base personalizada en DATABASE_URL. Las bases sin marca o de esquema antiguo no se migran automáticamente. Instalación y comandos completos: README.

QA independiente, Python 3.14.3: `.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp <temporal>`: 78 aprobadas, 0 fallidas, 1 omitida por permisos de enlaces simbólicos Windows, 1 advertencia Starlette/httpx, 10.51 s, salida 0. QA detectó 14 fallos iniciales de defaults SQLite, corregidos. Una ejecución intermedia tuvo 77 errores de preparación por borrado concurrente de su directorio temporal; repetida satisfactoriamente en ruta independiente. Reviewer revisó código y correcciones, sin identificar otro bloqueante; no ejecutó prueba de concurrencia real.

Prueba visual de agente con BD ficticia aislada: dashboard inicial cero; cliente a 30 días, bien y servicio; subtotal USD 950, impuesto USD 66.50, total USD 1,016.50; pago USD 100 y saldo/dashboard USD 916.50; detalle y factura manual registrados. No representa aceptación humana. Escenarios Bosque y Horizonte se conservan; la semilla incluye productos y una factura detallada sin cambiar totales anteriores. Arquitectura de alto nivel se conserva.

Architect Agent coordinó modelo/API y documentos; Developer Agent backend/semilla; QA Agent pruebas; Reviewer Agent revisión independiente; agente principal interfaz, integración y navegador. Ver `docs/ai-log.md` y `docs/change-control/COB-019.md`. Jack debe validar interfaz y políticas en `docs/human-acceptance.md`; diagrama original pendiente si está disponible; no fusionar PR #17 sin autorización. Candidato v3 sujeto a aceptación.

## Instantánea histórica — fase 4.1, 2026-12-14 20:30 (Panamá)

**Actualización posterior:** la rama `feature/COB-018-saldo-vencido` y `develop` se publicaron tras revisión y se integraron por avance rápido hasta `53dd68c`. GitHub Actions [49438880769](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49438880769) completó satisfactoriamente en `develop` para ese commit; también pasó [49438874931](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49438874931) en la rama feature. Issue #22 abierto, Project In Review; PR #17 actualizado y aún en borrador. Los resultados CI corresponden a `53dd68c`, no a commits documentales posteriores. Candidato `../CobraTo_Release_Candidate_v2.zip` generado a partir del commit documental posterior; sujeto a aceptación, no entrega definitiva.

Jack autorizó COB-018: bloqueo automático independiente por antigüedad o saldo vencido acumulado. El umbral general inicial es USD 10,000 y puede sobrescribirse por cliente; los cálculos usan centavos. Las causas y la restricción manual se conservan, y las alertas agregadas pertenecen al cliente. Implementación `ec2d80f` en `feature/COB-018-saldo-vencido`; issue [#22](https://github.com/Stelar0720/Semestral_Topicos_II/issues/22). Consultar Git para el estado y commits posteriores; esta instantánea se escribió antes de integración y publicación de la fase 4.1.

QA independiente: Python 3.14.3, `python -m pytest -q -p no:cacheprovider --basetemp <temporal>`, 59 aprobadas, 0 fallidas, 1 omitida, 1 advertencia, 9.10 s, salida 0. La omisión corresponde a enlaces simbólicos sin privilegios en Windows; la advertencia es Starlette/httpx. Antes de la corrección final de semilla se probó en venv limpio la instalación fijada, pip check, arranque, persistencia y restauración: 57 aprobadas, 1 omitida. QA además comprobó que una base antigua marcada no se cambia automáticamente y que el reset explícito la restaura; una base existente sin marca, aun vacía, se rechaza sin modificar.

Validación visual aislada: Horizonte ficticio inició con saldo USD 12,000, vencido USD 11,000, umbral USD 10,000 y restricción por saldo; un pago de USD 2,000 dejó USD 9,000 vencidos y crédito disponible. Dashboard inicial USD 21,500 total y USD 18,500 vencido. El escenario Bosque permanece; aceptación de Jack aún pendiente. El reset destruye los datos previos de la demo marcada: respaldar antes. No hay migración automática de esquema.

Architect revisó diseño y especificaciones; Developer implementó y corrigió guardia; QA ejecutó pruebas y detectó el archivo vacío sin marca; Reviewer revisó independientemente; principal coordinó, validó entorno limpio y navegador. Modelos heredados GPT-6 según entorno. Ver `docs/ai-log.md`, `docs/change-control/COB-018.md` y `tests/test_threshold41.py`. La validación visual del director y la integración a main siguen pendientes; PR #17 sigue borrador. La última CI consultada antes de esta fase fue exitosa para `0de8917`; no atribuir ese resultado al cambio nuevo.

Pendientes históricos P-001/P-002 corregidos en fase 4; P-003/004/005/007/009/010/011 siguen parciales por integración, aceptación, diagrama original, trazabilidad y entrega; P-006 requiere nuevo candidato; P-008 verificado con la limitación de migración; P-012 advertencia no bloqueante. Detalle histórico íntegro más abajo. Jack debe aceptar políticas y demo, proporcionar el diagrama original si está disponible y autorizar expresamente la integración de PR #17.

## Instantánea histórica — fase 4, 2026-12-14 14:34 (Panamá)

Jack autorizó las correcciones de fase 4 y las políticas iniciales: crédito 0/15/30/45/60 días, tolerancia 0, preventiva 7, bloqueo desde 30 y criticidad desde 60 días. La política inicial nueva levanta la restricción automática al bajar a 29 días; el umbral es configurable, y las restricciones manuales requieren acción explícita. Las bases existentes conservan su configuración: ajustar desde Configuración o restaurar conscientemente solo la demo marcada. Se excluyen Odoo, LLM/chatbots de producto y servicios externos. La atribución detallada elegida es una sola promesa elegible por pago, específica antes que general, sin repartir excedentes; queda a disposición de Jack para revisión.

Las correcciones se hicieron en `fix/COB-008-promesas-fechas`, basada en `e8473a6`; el commit funcional `c50bc02` corrige P-001/P-002 y el levantamiento inicial y contiene pruebas de QA, y `87e37a1` documenta la arquitectura y validación. Ambos se integraron por avance rápido en `develop` y se publicaron; el PR #17 sigue borrador hacia `main`, sin autorización de fusión ni aceptación humana. Consultar `git status` y `git log` para actualizaciones posteriores. La información anterior de fases 1–3 permanece más abajo como evidencia histórica, no como estado vigente.

| Incidencia | Antes | Estado de fase 4 / evidencia |
|---|---|---|
| P-001 | selección de cliente incorrecta | Corregida en `app/static/app.js`, revisada en navegador y con regresión de QA; issues #21 y #10 |
| P-002 | consulta histórica ambigua | Corregida: fechas no actuales rechazadas con 422; servicio interno conserva fecha controlada; #20, specs/api.md |
| P-003 | main solo documentación y CI sin ejecución | Parcial: Actions pasó en develop; PR #17 sigue sin fusionar y main conserva documentación inicial |
| P-004 | sin validación visual | Parcial: recorrido Bosque y navegación comprobados en copia aislada; aceptación personal de Jack pendiente |
| P-005 | diagramas pendientes | Parcial: final PNG/SVG/Draw.io creados y revisados; diagrama original enviado al profesor no localizado y solicitado a Jack |
| P-006 | ZIP anterior contenía entorno virtual | Candidato `../CobraTo_Release_Candidate.zip` generado al cierre de la fase y sujeto a aceptación; no es entrega definitiva |
| P-007 | documentación discordante | Parcial: specs y evidencias actualizadas; conservar matriz histórica y contrastar GitHub tras publicación |
| P-008 | sin lock ni prueba limpia | Corregido para Windows/Python 3.14: `requirements-lock.txt`, instalación limpia, pip check, reinicio y restauración; esquema futuro sin migración automática |
| P-009 | Project privado/atribución y aceptación | Parcial: no se cambió visibilidad ni autoría; acceso y aceptación de Jack pendientes |
| P-010 | huecos de pruebas | Parcial: regresiones y 38 aprobadas; cobertura cuantitativa y pruebas exhaustivas de accesibilidad no disponibles |
| P-011 | falta spec AI log/presentación | Parcial: `specs/ai-log.md` creado; presentación, diagrama original y entrega pendientes |
| P-012 | advertencia de dependencias | Abierto no bloqueante: advertencia Starlette/httpx; no se actualizaron dependencias indiscriminadamente |

**Validación real:** QA independiente reportó Python 3.14.3, 38 aprobadas, 0 fallidas/omitidas, 1 advertencia, 7.54 s; una ejecución posterior 38 aprobadas, 2 advertencias, 6.16 s, salida 0. En venv limpio: instalación fijada, `pip check` correcto y 38 aprobadas, 1 advertencia, 5.67 s. Bosque en datos ficticios: saldo $3,800 → $3,700 → $0, cartera $9,500 → $9,400 → $5,700 y crédito restringido → disponible; reinicio y reset en copia aislada comprobados. Navegador revisó el recorrido y pantallas, sin errores JS registrados; falta aceptación de Jack. Ver `docs/phase4/VALIDACION.md`.

**Equipo real:** Developer Agent implementó y ajustó políticas; QA Agent hizo regresiones y ejecutó suite; Reviewer Agent revisó independientemente y detectó el ajuste 30/29; Architect Agent generó los diagramas y formulario; principal integró, probó instalación limpia y recorrido visual. Modelo heredado GPT-6 según instrucciones del entorno. `docs/human-acceptance.md` está sin firmar; el original del diagrama sigue solicitado a Jack. Ninguna revisión o aprobación humana adicional se presume.

Los issues P-001 #21 y P-002 #20 permanecen abiertos y se movieron a In Review en el Project; la descripción del PR #17 se actualizó con validación y riesgos. GitHub Actions `Tests` pasó en `develop` para `ee11dec`: 38 aprobadas y una advertencia en 2.46 s, Python 3.14.10; [ejecución 49375300051](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49375300051). GitHub también advirtió deprecaciones de Node en sus acciones; verificar ejecuciones posteriores al actualizar documentación.

**Siguientes pasos:** Jack valida la interfaz y reglas con `docs/human-acceptance.md`, proporciona el diagrama original si está disponible y decide visibilidad del Project y autorización del PR. Verificar el último check antes de integrar. No integrar a main ni declarar entrega final sin autorización expresa.

## Instantánea histórica — fase 3

**Actualizado entonces:** 2026-12-13, 22:32, America/Panama (UTC−05). **Rama inspeccionada:** `develop`. **Último commit de código probado:** `b732287`. La información de esta sección y las siguientes describe la auditoría de fase 3; el estado vigente figura arriba.

## 1. Proyecto y resumen ejecutivo

Jack García, grupo 1GS241, Universidad Tecnológica de Panamá, Tópicos Especiales II, profesor Regis Rivera; entrega 16 de diciembre de 2026. CobraTo demuestra gestión local de cuentas por cobrar: clientes, facturas, pagos, morosidad, promesas, alertas y restricciones. Aprobado como prototipo independiente con datos ficticios; quedan fuera Odoo, chatbots/LLM en producto, facturación electrónica, contabilidad integral y servicios bancarios.

La API y las reglas principales funcionan en pruebas aisladas: 23 pytest aprobadas y recorrido Bosque por API. Falta validación visual y aceptación de Jack; se detectaron preselección incorrecta de cliente en formulario de promesa y ambigüedad de consulta histórica. `main` no tiene aplicación; PR #17 no fusionado y CI sin ejecuciones. Siguiente paso: Jack revisa y autoriza la fase 4 y decide reglas, presentación e integración.

## 2. Historial de fases

| Fase | Fecha | Objetivo y resultado | Estado / evidencia / participantes |
|---|---|---|---|
| 1 Descubrimiento | 2026-12-13 | Auditoría estática del módulo de referencia y especificaciones | Completo para preparación; docs/discovery.md y ai-log; Analyst, Architect, Reviewer y principal |
| 2 Desarrollo | 2026-12-13 | Prototipo, pruebas, revisión local | Parcial: falta aceptación visual; app/, tests/, docs/review.md; Architect, Developer, QA, Reviewer, principal |
| 2.5 GitHub | 2026-12-13 | Publicación, tablero, issues y PR | Parcial: PR/CI pendientes; docs/github-evidence.md; principal y Jack |
| 3 Auditoría | 2026-12-13 | Inspección independiente, pruebas y evidencias | Completo como auditoría, hallazgos abiertos; docs/audit/; QA, Reviewer, Architect y principal |
| 4 Correcciones y cierre | futura | Resolver hallazgos autorizados | Pendiente; autorización de Jack |
| 5 Presentación y sustentación | futura | Demostrar proyecto | Pendiente; instructivo ≤4 minutos/≤5 diapositivas |
| 6 Entrega final | futura | Entregar evidencias y proyecto | Pendiente; confirmar entrega y logística |

## 3. Estado funcional

Todos los resultados siguientes son automáticos o por API; Jack no ha validado visualmente.

| Función | Estado | Validación/evidencia | Pendiente |
|---|---|---|---|
| Dashboard | Implementado, probado | pytest y Bosque; app/services.py | navegador; corte histórico P-002 |
| Clientes | Implementado, probado | API y tests/test_collection_api.py | interfaz y accesibilidad |
| Facturas | Implementado, probado | API, condiciones y saldos | revisión visual |
| Estados de cuenta | Parcial | detalle cliente incluye facturas y pagos, app/main.py | no hay exportación/PDF; aceptación |
| Pagos | Implementado, probado | parciales, completos, sobrepago y concurrencia; pytest | recorrido visual |
| Condiciones y vencimientos | Implementado, probado | 0/15/30/45/60 y fronteras; pytest | aceptación reglas |
| Antigüedad/morosidad | Implementado, probado | bandas y tolerancia; pytest | interpretación `as_of` |
| Promesas | Implementado, probado parcialmente | cumplimiento/incumplimiento API | P-001, generales simultáneas |
| Recordatorios | Implementado, probado | simulación e historial en API | navegador |
| Alertas | Implementado, probado | preventiva, vencimiento, deduplicación | revisión visual |
| Restricciones | Implementado, probado | bloqueo y levantamiento, historial | aprobación humana de política |
| Configuración | Implementado, probado | API de umbrales | aprobación de valores |
| Persistencia | Probado parcialmente | conexión SQLite nueva | reinicio real y migraciones |
| Datos de demo | Probado parcialmente | seed/restauración marcada en temporal | paquete limpio y ensayo visual |

Detalle de comandos, resultados y lista manual: `docs/audit/VALIDACION_FUNCIONAL.md` y `TEST_RESULTS.txt`.

## 4. Arquitectura y reglas

Propuesta histórica en `git show 0b8552e:specs/architecture.md`: Python/FastAPI, SQLAlchemy, SQLite, Jinja2, Bootstrap, Chart.js, Alembic y eventual integración IA. Implementación real omite los últimos componentes por simplificación y exclusión de IA; usa HTML/CSS/JS estáticos, FastAPI/Uvicorn, SQLAlchemy y SQLite; pytest/httpx para pruebas. No hay CDN, Odoo, LLM o MCP de producto identificados. `requirements.txt` usa rangos sin lock; `create_all` no migra bases anteriores.

```mermaid
flowchart LR
  UI[HTML CSS JavaScript] -->|HTTP local| API[FastAPI app/main.py]
  API --> DOMAIN[Reglas app/services.py]
  DOMAIN --> ORM[SQLAlchemy app/models.py]
  ORM --> DB[(SQLite local)]
  SEED[Datos ficticios app/seed.py] --> DB
  TEST[pytest tests/] --> API
```

Modelo: clientes → facturas → pagos; promesas y recordatorios asociados a clientes/facturas; alertas, historial de restricciones y política. Ver `specs/data-model.md`. Diagramas gráficos original y final requeridos para presentación están pendientes; el Mermaid anterior consolida la arquitectura actual, no sustituye el entregable gráfico solicitado.

Reglas implementadas (`app/services.py`, `app/main.py`): vencimiento = emisión + 0/15/30/45/60 días; saldo en centavos = total − pagos y no admite sobrepago; bandas vigente, 1–7, 8–15, 16–30, 31–60 y >60; mora tras tolerancia; alerta preventiva/vencida sin duplicado por factura/tipo; promesas se cumplen por pagos elegibles y vencen tras la fecha; bloqueos automáticos por umbral y levantamiento según política, manuales exigen acción explícita. Jack aprobó alcance y condiciones; detalles de umbrales, atribución y restricción automática siguen como propuestas técnicas por validar.

## 5. Git, GitHub y trazabilidad

Repositorio público https://github.com/Stelar0720/Semestral_Topicos_II; Project privado https://github.com/users/Stelar0720/projects/5. Default `main` (0b8552e, documentación inicial); `develop` (b732287), `feature/COB-002-prototipo` (3dcd0d8) y `fix/COB-013-etiquetas-contexto` (e038736) publicados. Ocho commits observados: 0b8552e análisis, 846b4b1 arquitectura, a59f7c7 interfaz, 2a5395a backend, ca5a986 QA, 3dcd0d8 revisión, e038736 corrección, b732287 GitHub. Autores Git figuran bajo identidad configurada de Jack; los mensajes y AI log documentan contribución real de agentes, sin reescritura de autoría.

PR [#17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17) abierto en borrador, develop → main, sin reviews remotas ni checks; revisión local `docs/review.md`. Actions habilitado pero lista de ejecuciones vacía y 0 workflows en default. No se fusionó PR. Consulta en vivo 2026-12-13: Project 1 Done, 12 In Review, 3 Todo; #15 cerrado y 15 abiertos. Issues fueron creados retrospectivamente.

Verificación adicional 2026-12-13 22:32: GitHub compara por defecto las ramas con `main` y puede mostrar «Compare & pull request» para COB-002 y COB-013. Contra `develop`, GitHub informó cero commits por delante para ambas (COB-002 está dos detrás y COB-013 uno detrás, respecto de b732287). Sus cambios ya están integrados en develop; no se creó un PR duplicado. El PR #17 es el que propone integrar develop en main.

| Historia | Issue | Prioridad | Project | Evidencia |
|---|---:|---|---|---|
| COB-001 | #15 | P0 | Done | 0b8552e |
| COB-002 | #16 | P0 | In Review | 2a5395a |
| COB-003 | #1 | P0 | In Review | 2a5395a |
| COB-004 | #13 | P0 | In Review | 2a5395a |
| COB-005 | #14 | P0 | In Review | 2a5395a |
| COB-006 | #6 | P0 | In Review | 2a5395a |
| COB-007 | #12 | P0 | In Review | a59f7c7, 2a5395a |
| COB-008 | #10 | P1 | In Review | 2a5395a |
| COB-009 | #2 | P0 | In Review | 2a5395a |
| COB-010 | #11 | P0 | In Review | 2a5395a |
| COB-011 | #4 | P1 | In Review | 2a5395a |
| COB-012 | #5 | P0 | In Review | ca5a986 |
| COB-013 | #9 | P1 | In Review | 3dcd0d8 |
| COB-014 | — | — | Excluido | decisión de Jack |
| COB-015 | #8 | P0 | Todo | auditoría / revisión humana pendiente |
| COB-016 | #3 | P0 | Todo | validación visual pendiente |
| COB-017 | #7 | P1 | Todo | entrega pendiente |

Enlaces y campos detallados: `docs/github-evidence.md` y `docs/audit/GITHUB_STATUS.md`.

## 6. Multiagentes e IA

Roles definidos en AGENTS.md: Analyst, Architect, Developer, QA, Reviewer; Jack dirige y valida. En fase 1 actuaron Analyst/Architect/Reviewer; fase 2 Architect/Developer/QA/Reviewer; en esta auditoría actuaron QA, Reviewer y Architect de manera independiente y el principal consolidó. Modelo heredado GPT-6 según instrucciones de entorno; no se dispone de versiones específicas por agente. QA ejecutó pruebas y Bosque aislado; Reviewer revisó código/seguridad y reprodujo corte histórico; Architect inspeccionó arquitectura e instructivo PDF. Sus resultados y archivos están en docs/audit y docs/ai-log.md. Se consultaron skills locales de análisis, desarrollo, pruebas y revisión a lo largo del proyecto; MCP es herramienta del entorno cuando corresponde, sin integración de IA en producto. No atribuir acciones no ejecutadas.

## 7. Pruebas y calidad

Última ejecución propia 2026-12-13, `develop` b732287, Python 3.14.3: `.venv\\Scripts\\python.exe -m pytest -q`, **23 aprobadas, 0 fallidas, 0 omitidas, 1 advertencia, 3.45 s, salida 0**. Texto del resumen real: `23 passed, 1 warning in 3.45s`. La advertencia es `StarletteDeprecationWarning` por httpx/TestClient; `coverage` no instalado, sin porcentaje. Salida completa: `docs/audit/TEST_RESULTS.txt`.

QA también ejecutó Bosque en SQLite temporal (moroso, alerta, restricción, promesa, pago parcial, dashboard, pago completo y levantamiento); salida 0 tras resolver limpieza de archivo temporal bloqueado en primera ejecución. Uvicorn real con SQLite temporal respondió 200 en `/` y `/api/dashboard`. Navegador no disponible; ningún flujo visual fue validado por Jack. Defectos de fase 2 y correcciones anteriores constan en `docs/review.md`; defectos nuevos permanecen sin corregir en `docs/audit/PENDIENTES.md`.

## 8. Cumplimiento académico

Fuente: `../DSaIA-ProyectoFinal-1GS241.pdf`; detalle y criterios verificables en `docs/audit/MATRIZ_CUMPLIMIENTO.md`.

| Requisito | Estado | Evidencia / observaciones |
|---|---|---|
| Git, ramas, issues | Completo | GitHub y GIT_BRANCHES; issues retrospectivos |
| Commits identificables | Parcial | mensajes por rol, identidad Git común; ai-log |
| PR/equivalente | Parcial | PR #17 borrador y revisión local, sin fusión |
| Historial | Completo | CHANGELOG y GIT_HISTORY |
| Unitarias | Completo | TEST_RESULTS, tests/ |
| Automatizadas | Parcial | locales aprobadas; CI remoto sin ejecución |
| Modelo de datos | Completo | app/models.py, specs/data-model.md |
| Arquitectura original/final | Parcial | texto histórico/actual; gráficos pendientes |
| README | Parcial | comandos presentes; instalación limpia no validada |
| AI Development Log | Completo | docs/ai-log.md, seguimiento futuro |
| Especificaciones | Parcial | specs/; falta confirmar ubicación de spec AI log y aprobar reglas |
| Multiagentes y skills | Completo | AGENTS, skills y AI log, ejecuciones reales |
| Markdown | Completo | specs/, docs/, README |
| MCP | Parcial | uso del entorno; integración al producto no aplica por exclusión; interpretación académica por confirmar |
| Aplicación y demo | Parcial | API aislada validada; visual, aceptación y paquete pendientes |
| Presentación | Pendiente | ≤4 min y ≤5 diapositivas; falta preparación |
| Entrega final | Pendiente | Teams 16 diciembre antes 17:30; confirmar con profesor |

## 9. Incidencias y decisiones

No se detectó P0 de ejecución en pruebas aisladas; P1: P-001 selección de cliente, P-002 corte histórico ambiguo, P-003 main/CI, P-004 validación visual, P-005 diagramas, P-006 ZIP, P-007 documentación, P-008 reproducibilidad, P-009 acceso/atribución, P-010 cobertura, P-011 presentación/spec AI log. P2: P-012 advertencia de dependencias. **Cada incidencia**, su evidencia, impacto, archivo, estado, corrección propuesta y aceptación se detalla en `docs/audit/PENDIENTES.md`. Ya resueltos antes de esta fase: evaluación con fecha arbitraria, bloqueo manual, alerta preventiva y etiquetas; evidencia `docs/review.md`.

Decisiones de Jack: aceptar o ajustar reglas de crédito/promesas y semántica histórica; aprobar correcciones de fase 4; decidir visibilidad de Project y autorización de integración #17; ejecutar/aceptar demo visual y validar entrega. No se presume ninguna aprobación.

## 10. Cambios de esta intervención

Se crean `PROJECT_STATUS.md` y nueve archivos `docs/audit/`; se modifican `AGENTS.md` y `docs/ai-log.md`. Sin código funcional, funcionalidades, correcciones, eliminaciones persistentes de archivos del proyecto, issues o estados remotos modificados durante la auditoría. Se ejecutaron pytest y Uvicorn con base temporal; QA y Reviewer realizaron pruebas aisladas. La publicación posterior solicitada por Jack agrupa estos documentos en un commit nuevo de `develop`; el estado de sincronización se verifica con `git status` y el PR #17. El estado inicial limpio se observó antes de capturar evidencias; `GIT_STATUS.txt` incluye el capturador temporal de auditoría, luego retirado.

## 11. Estructura relevante

```text
CobraTo/
├── app/                 API, reglas, modelos, persistencia, seed y static/
├── tests/               pruebas API y seed
├── specs/               alcance, arquitectura, reglas, datos, API y aceptación
├── docs/audit/          hallazgos, matriz y resultados de fase 3
├── docs/                backlog, AI log, demo, revisión y evidencia GitHub
├── skills/              guías de análisis, desarrollo, pruebas y revisión
├── .github/workflows/   workflow de pytest
├── requirements.txt     dependencias
├── AGENTS.md            roles y protocolo de seguimiento
├── PROJECT_STATUS.md    este documento maestro
└── README.md            instrucciones de ejecución
```

Se excluyen `.git`, `.venv`, cachés y bases generadas. El ZIP anterior incluye `.venv` y carece de evidencia GitHub; no usarlo como paquete final.

## 12. Ejecución y plan

Requisitos: Python 3.13/3.14 y pip. En PowerShell desde CobraTo:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m app.seed
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
.\.venv\Scripts\python.exe -m pytest -q
```

Abrir http://127.0.0.1:8000. Inicializar semilla antes del servidor. Para restaurar, detenerlo y ejecutar `.\.venv\Scripts\python.exe -m app.seed --reset`; solo base demo marcada. Ensayar Bosque Digital según `docs/demo-script.md`, verificando el cliente seleccionado al crear promesa. Uso local con datos ficticios, sin autenticación; no usar datos reales.

Próximos pasos, sujetos a aprobación: (1) Jack valida hallazgos y reglas, evidencia de decisión; (2) fase 4 corrige P1 y agrega pruebas, evidencia pytest/CI; (3) verificar visualmente, producir diagramas y paquete limpio, evidencia de demo y cumplimiento; (4) revisar PR y solicitar autorización explícita de fusión; (5) preparar presentación y entrega conforme al instructivo. No iniciar correcciones antes de aprobación.
