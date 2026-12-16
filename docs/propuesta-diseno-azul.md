# Propuesta de diseño para CobraTo

Estado: propuesta para revisión, 15 de diciembre de 2026. Basada en la lectura de `app/static/index.html`, `style.css` y `app.js`; no se realizó una inspección visual ni pruebas con usuarios. La [maqueta](propuesta-diseno-azul.html) es ilustrativa y utiliza datos ficticios.

## Dirección

CobraTo es una aplicación web de gestión de cobros. Se asume que la usan personas administrativas que necesitan identificar deuda, consultar clientes y registrar seguimiento con rapidez. Se propone una interfaz de trabajo sobria y compacta, inspirada en la claridad de los sistemas ERP: navegación persistente, listas legibles y documentos con acciones visibles. La identidad, los componentes y la organización visual serán propios de CobraTo.

El azul `#0f2c5a` define la marca; superficies claras, bordes discretos y un azul de acción complementan la paleta. El objetivo es mejorar la orientación y la lectura sin alterar las reglas de cobro ni prometer funciones aún no implementadas.

## Hallazgos y propuestas

| Área | Observación en el código actual | Propuesta |
|---|---|---|
| Navegación | Ocho módulos comparten un menú verde; el elemento activo depende de una clase visual. | Usar azul oscuro en la barra, iconos coherentes y estado activo con texto y `aria-current`. En móvil, anunciar si el menú está abierto y permitir cerrarlo con teclado. |
| Resumen | Hay cuatro indicadores, antigüedad, clientes prioritarios, alertas y recordatorios. La cabecera dice «Datos actualizados» y el panel «Información en vivo» sin indicar cuándo se consultaron. | Mantener las métricas, destacar cartera vencida y convertir la zona inferior en prioridades de seguimiento. Mostrar hora real de actualización solo si se implementa; no insinuar actualización continua. |
| Clientes | El directorio busca por nombre; el detalle reúne saldos, facturas, pagos y restricciones en una pantalla extensa. | Conservar búsqueda y detalle; jerarquizar identidad y crédito, luego cartera y los historiales. Añadir títulos y espacios claros; considerar pestañas solo si se validan con usuarios y teclado. |
| Productos | Hay búsqueda, filtros de tipo y estado y acciones de editar/archivar. | Conservar filtros, alinear importes a la derecha y diferenciar visualmente estado y acciones. Confirmar archivado/reactivación con texto claro. |
| Facturas y pagos | La lista filtra por texto y estado; el detalle permite registrar pago; la creación ya tiene vista propia y aviso por cambios sin guardar. | Mantener ese flujo. Dar más peso a número, estado y saldo; ordenar encabezado, líneas, totales y pagos. En móvil, permitir desplazamiento horizontal y conservar encabezados comprensibles. |
| Promesas | La lista presenta compromiso, monto, pagado y estado. | Destacar fecha y estado; proponer búsqueda o filtros como ampliación a validar, no como capacidad existente. |
| Recordatorios | El envío se identifica como simulado y existe historial. El cierre del diálogo de historial usa `×` sin nombre accesible explícito. | Mantener visible «simulado», mejorar jerarquía de fecha y seguimiento, y nombrar el botón «Cerrar historial». |
| Alertas | Se puede evaluar la cartera y consultar criticidad y estado. | Dar prioridad visual a criticidad y causa, conservando etiquetas textuales; explicar el resultado de la evaluación junto a la acción. |
| Políticas | Seis campos aparecen en una sola lista sin explicación adicional. | Agrupar en tolerancia y alertas, restricción y levantamiento, y umbral; explicar unidades y consecuencias antes de guardar, sin cambiar las reglas. |
| Formularios y errores | El diálogo genérico muestra errores mediante `notify`, situado fuera del diálogo; los campos tienen etiquetas pero no errores asociados. | Mostrar errores dentro del formulario, junto al campo correspondiente, y conservarlos hasta corregirlos. Asociar mensajes con `aria-describedby` y anunciar errores de envío. |
| Estados vacíos y búsqueda | `table()` muestra «No hay registros para mostrar» solo cuando la lista original está vacía; los filtros ocultan filas sin mensaje cuando no hay coincidencias. | Diferenciar «Aún no hay registros» de «Sin resultados para estos filtros»; ofrecer crear o limpiar filtros según el caso. |
| Teclado y contraste | CSS elimina `outline` en campos y solo cambia su borde al enfocar; la auditoría de contraste y navegación no se ha ejecutado. | Añadir anillo `:focus-visible` para controles, revisar contraste real y probar navegación, diálogos y foco en móvil y escritorio. |

## Flujo principal propuesto

Resumen → clientes prioritarios o facturas vencidas → detalle del cliente o factura → registrar pago o promesa → confirmación junto al documento → saldo e historial actualizados. La creación de factura conserva su pantalla, sus líneas, cálculo de ITBMS y protección ante descarte. Recordatorios continúan siendo simulados.

## Sistema visual inicial

| Token | Valor | Uso propuesto |
|---|---|---|
| Marca | `#0f2c5a` | Navegación, identidad y títulos destacados |
| Acción | `#1d4ed8` | Botones y enlaces principales; verificar contraste por combinación |
| Fondo | `#f3f6fa` | Fondo general |
| Superficie | `#ffffff` | Paneles, formularios y tablas |
| Texto | `#172b4d` | Texto principal |
| Texto secundario | `#52657e` | Ayudas y etiquetas |
| Borde | `#d9e2ef` | Separadores y campos |
| Éxito / aviso / error | `#166534` / `#92400e` / `#b42318` | Estados con etiqueta textual, no solo color |

Tipografía: Inter si ya está disponible, con `system-ui` como alternativa. Escala sugerida 12/14/16/20/24/32 px; números tabulares para importes. Espaciado basado en 8 px, con excepciones de 4 px para detalles; radios 8–12 px. Componentes: navegación, cabecera, botón primario y secundario, campo, filtro, tarjeta de indicador, tabla, etiqueta, aviso y diálogo nativo. Evitar depender de un nuevo framework para la propuesta.

## Estados y validación antes de implementar

- Definir carga, vacío, sin coincidencias, error, éxito, deshabilitado y cambios sin guardar para cada flujo; nunca ocultar errores importantes detrás de un aviso temporal.
- Probar con teclado: orden y visibilidad del foco, menú móvil, apertura y cierre de diálogos y retorno al control de origen. Revisar nombres accesibles, etiquetas y anuncios de errores.
- Comprobar contraste de texto e indicadores, áreas táctiles de al menos 44 px donde sea posible y uso a 320 px, 768 px y escritorio. Revisar tablas anchas con desplazamiento visible.
- Validar con datos ficticios: crear factura, registrar pago parcial, consultar historial, restricción, promesa, recordatorio simulado y cambio de políticas. Revisar lectura de cifras, vencimientos y estados con el usuario.

## Orden sugerido

1. Validar la dirección visual y la maqueta con Jack.
2. Ajustar tokens, navegación, componentes y accesibilidad compartida.
3. Rediseñar resumen, listas y detalle de cliente; luego facturas y pago, protegiendo sus pruebas existentes.
4. Completar promesas, recordatorios, alertas y políticas; ejecutar regresiones y revisión visual responsive.

Los filtros adicionales y cualquier cambio de comportamiento requieren definición y aprobación antes de implementarlos. Esta propuesta no equivale a aceptación del producto.
