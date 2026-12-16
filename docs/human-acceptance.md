# CobraTo — formulario de aceptación humana

**Director:** Jack García. Este formulario está pendiente de revisión: ninguna casilla marcada ni firma representa una aceptación ya otorgada. Utiliza exclusivamente los datos ficticios de la demostración y anota los resultados reales.

## Preparación

1. Revisa el README y utiliza el candidato de entrega que vayas a evaluar. Inicializa la demo antes de arrancar el servidor.
2. Anota la rama y el commit exactos evaluados. Si restauras la demostración, detén el servidor y sigue el procedimiento de README; la restauración elimina los cambios de la base de demo marcada.
3. Ejecuta el recorrido de Bosque Digital del guion de demostración. Registra incidencias o dudas sin atribuir resultados no observados.

- Fecha y hora: ______________________________
- Rama y commit evaluados: ______________________________
- Entorno (sistema, Python y navegador): ______________________________

## Lista de comprobación del director

Marca cada casilla solo después de verificarla personalmente. Una casilla sin marcar significa pendiente o no aceptada; explica cualquier excepción en las observaciones.

- [ ] **Diseño visual:** la interfaz es legible, consistente y usable en la pantalla de presentación.
- [ ] **Dashboard:** los indicadores, la cartera vencida y las bandas coinciden con la información consultada.
- [ ] **Clientes:** puedo consultar y editar un cliente ficticio y su condición de crédito.
- [ ] **Facturas y estado de cuenta:** puedo identificar facturas pendientes y vencidas, saldos y movimientos del cliente.
- [ ] **Promesas:** al abrir una promesa desde el cliente o una factura se conserva el cliente y la relación esperada; el estado corresponde a los pagos elegibles.
- [ ] **Pagos:** puedo registrar pagos parciales y completos; el saldo e indicadores cambian; el sistema rechaza un sobrepago.
- [ ] **Alertas:** las alertas reflejan las condiciones de cartera y se evitan duplicados activos.
- [ ] **Restricciones:** puedo consultar su historial; las automáticas y manuales se aplican y levantan conforme a la política.
- [ ] **Configuración:** puedo consultar y modificar las políticas disponibles y sus valores se conservan.
- [ ] **Políticas de negocio:** acepto para esta demostración las condiciones, tolerancia, umbrales, atribución de pagos y restricciones documentados en `specs/business-rules.md`.
- [ ] **Persistencia:** tras reiniciar el servidor conservo los datos creados, salvo que restaure expresamente la demo.
- [ ] **Escenario de demostración:** completo el recorrido Bosque Digital y verifico los valores iniciales, pagos, saldo final e indicadores.
- [ ] **Integración en main:** autorizo expresamente la integración del PR #17 después de revisar los cambios y resultados disponibles.

## Observaciones y decisiones

Resultados observados, diferencias frente al comportamiento esperado, incidencias, excepciones o cambios solicitados:

________________________________________________________________________________

________________________________________________________________________________

________________________________________________________________________________

Decisiones sobre las políticas, el Project de GitHub, la presentación o la integración:

________________________________________________________________________________

## Resultado personal

- [ ] Aceptado para la demostración académica.
- [ ] Aceptado con observaciones registradas.
- [ ] No aceptado; correcciones pendientes.

Nombre: ______________________________  Fecha: ______________________________

Firma o confirmación personal: _____________________________________________

## Registrar tu contribución en Git

Después de completar el formulario, revisa `git status` y el contenido de este archivo. Cuando estés conforme con tus datos de autor configurados, puedes registrar **tu propio** cambio desde la raíz de CobraTo con:

```powershell
git add docs/human-acceptance.md
git commit --only -m "docs(human): registrar validación de CobraTo" -- docs/human-acceptance.md
```

Comprueba el commit y sus datos con `git log -1 --format=fuller`. El commit solo documenta lo que escribiste; no fusiona el PR ni publica cambios. Decide cuándo publicar la rama según el flujo acordado. Si aún no quieres aceptar o publicar, deja el formulario sin completar o sin commit.

## Verificación adicional fase 4.1 — pendiente de Jack
- [ ] Revisar umbral general y particular, y herencia al eliminar el particular.
- [ ] Verificar causas de restricción, alerta y levantamiento con Horizonte.
- [ ] Comprobar conservación de restricciones manuales y políticas autorizadas.
Observaciones: ____________________ Fecha: __________ Resultado: __________

## Verificación fase 4.3 — pendiente de Jack
- [ ] Crear, editar, buscar, filtrar, archivar y reactivar productos.
- [ ] Registrar facturas manuales y detalladas, comprobar cantidad entera, ITBMS 0/7% y datos históricos.
- [ ] Validar pago y dashboard, crédito restringido y ambas modalidades de inicialización.
Observaciones: ____________________ Fecha: __________ Resultado: __________

## Revalidación de facturas — fase 4.4.1 (pendiente de Jack)
- [ ] Revisar listado, buscador, filtros y apertura de facturas.
- [ ] Comprobar formulario individual, productos, totales, restricciones y advertencia de descarte.
- [ ] Registrar factura y pago; comprobar saldo y consulta de facturas históricas sin líneas.
Observaciones: ____________________ Fecha: __________ Resultado: __________

## Confirmación del director — solicitud de fase 4.5
Jack García indicó haber realizado pruebas personales, aceptación inicial, validación de la experiencia de facturación y pruebas finales de diseño; expresó satisfacción con la funcionalidad y autorizó cierre técnico, integración y publicación. Esta declaración no identifica resultados por casilla, firma ni validación de dispositivos específicos. Las casillas anteriores se conservan sin modificar.
