# Validación fase 4 — 13 y 14 de diciembre de 2026

Código: rama `fix/COB-008-promesas-fechas` basada en `e8473a6`, con correcciones de fase 4. Los resultados de fase 3 se conservan en `../audit/`.

## Pruebas

QA independiente: Windows, Python 3.14.3, `.venv\Scripts\python.exe -m pytest -q`: **38 aprobadas, 0 fallidas, 0 omitidas, 1 advertencia, 7.54 s, salida 0**. Cubre fecha pública, cliente/factura, promesas simultáneas y excedente, política 30/29, restricciones manuales y flujo Bosque. La prueba JavaScript ejecuta la función real en Node con DOM simulado; no sustituye la inspección en navegador. La advertencia `StarletteDeprecationWarning` sobre httpx/TestClient no impidió ejecución.

Ejecución de comprobación posterior: `.venv\Scripts\python.exe -m pytest -q --basetemp <temporal propio>`: **38 aprobadas, 2 advertencias, 6.16 s, salida 0**; además de Starlette hubo `PytestCacheWarning` por la caché local. `node --check app/static/app.js`: salida 0. Sin medición cuantitativa de cobertura.

## Reproducción limpia

Se copió el código y tests a un directorio temporal independiente, se creó un venv con Python 3.14.3, se instaló `requirements-lock.txt`, se ejecutó `pip check` sin conflictos, se inicializó la demo y se ejecutó pytest con `--basetemp` propio: **38 aprobadas, 1 advertencia, 5.67 s, salida 0**. Uvicorn se inició sobre la copia, se verificaron datos tras detener y reiniciar el servidor, se pagó la factura y se restauró la base de demo marcada. El primer intento sin acceso a red falló al descargar paquetes; un segundo intento instaló correctamente pero pytest no pudo acceder a su directorio temporal compartido de Windows (37 errores de preparación); se repitió con `--basetemp` aislado y terminó correctamente. No se borraron bases del usuario.

## Bosque Digital en copia aislada

| Indicador | Inicial | Tras pago parcial de $100 | Tras pago restante de $3,700 |
|---|---:|---:|---:|
| Saldo Bosque | $3,800 | $3,700 | $0 |
| Cuentas por cobrar | $9,500 | $9,400 | $5,700 |
| Cartera vencida | $7,500 | — | $3,700 |
| Restricción Bosque | Activa | Activa | Levantada |

Se registró una promesa de $100 y quedó cumplida; el saldo parcial persistió tras reiniciar. Restaurar la demo devolvió la cartera a $9,500. Los valores son ficticios y dependen de la semilla y la fecha de ejecución.

## Navegador

El 14 de diciembre se abrió una copia temporal aislada en navegador. Se observó dashboard, ficha y factura de Bosque, su estado moroso/restringido, selección correcta de cliente y factura en promesa, mensajes de éxito, pagos de $100 y $3,700, saldo cero, historial y levantamiento; el dashboard final mostró $5,700 por cobrar y $3,700 vencidos. Se navegaron pantallas de promesas, recordatorios, alertas, políticas, facturas y clientes; consola consultada sin errores JavaScript en la sesión. Esta comprobación no cubre exhaustivamente todos los formularios, accesibilidad, tamaños de pantalla ni sustituye la aceptación de Jack. `favicon.ico` devolvió 404 en el registro del servidor, sin impedir la demo.

## GitHub Actions

El workflow `Tests` en `develop`, commit `ee11dec`, terminó correctamente en [ejecución 49375300051](https://github.com/Stelar0720/Semestral_Topicos_II/actions/runs/49375300051): Python 3.14.10 en Ubuntu, **38 passed, 1 warning in 2.46s**. El job y sus pasos finalizaron con éxito. Las acciones también imprimieron avisos sobre deprecaciones de Node; no se declara que se hayan corregido. El commit de documentación posterior requiere su propia verificación.
