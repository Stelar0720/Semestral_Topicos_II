# AI Development Log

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
