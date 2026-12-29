# Datos ampliados y nombres naturales

El usuario autorizó ampliar el sitio ficticio `melissa-sqlite.localhost`, retirar
las etiquetas visibles DEMO, inventar nombres y agregar empleados. Se conserva
la empresa **MELISA Desarrollo** y el origen ficticio en los manifiestos privados.
No se importaron datos reales ni se inventaron identificaciones fiscales.

## Resultado

803 fichas renombradas mediante el mecanismo normal de Frappe, incluidas las
relaciones de documentos y contactos. Los importes, cantidades y saldos existentes
se comprobaron antes/después del primer lote de nombres y no cambiaron por él.
Los nombres antiguos permanecen en el historial y en el manifiesto de auditoría.

El nuevo manifiesto registra 2.542 altas entre maestros, personal y operaciones.
Incluye 1.000 documentos comerciales adicionales a los 1.000 del conjunto inicial.

| Área | Estado al terminar |
|---|---:|
| Clientes | 301 |
| Proveedores | 61 |
| Artículos, incluidos 5 de activo fijo | 456 |
| Empleados | 41 |
| Facturas de venta | 652 |
| Facturas de compra | 351 |
| Cobros y pagos | 352 |
| Cotizaciones | 350 |
| Pedidos de venta / compra | 100 / 200 |
| Nóminas individuales | 121 |
| Asistencias | 400 |
| Asignaciones / solicitudes de vacaciones | 40 / 10 |
| Solicitudes de gastos | 20 |
| Asientos de diario | 22 |
| Traslados de inventario | 20 |
| Contactos / direcciones | 430 / 70 |
| Activos en borrador | 5 |

También hay siete departamentos nuevos, siete cargos, tres sucursales, una
bodega adicional, cuenta bancaria ficticia, cuarenta seguimientos y recepciones/
entregas en borrador. Los borradores no se contabilizan como operaciones confirmadas.

Las 120 nóminas nuevas corresponden a septiembre, octubre y noviembre de 2026,
con sueldo ordinario y auxilio de transporte. Se usa el cálculo estándar del ERP;
no certifican prestaciones, deducciones ni cumplimiento laboral nicaragüense.
Los tres lotes de planilla permanecen en borrador; no se simulan pagos bancarios
externos ni se hacen pasar por enviados.

## Validación y conservación

`verify_population.py` comprobó estados de los registros, las 120 nóminas nuevas,
saldos de las nuevas facturas, vínculos de clientes/proveedores/productos,
451 artículos de inventario contra el kardex, cero comprobantes descuadrados
y `PRAGMA integrity_check = ok`. El stock actual conciliado es 57.010 unidades.
Las búsquedas se reconstruyeron con la API oficial tras los cambios de nombres.

La comprobación HTTP autenticada pasó 6/6: empleados, facturas, clientes,
proveedores, productos y catálogo del punto de venta. Evidencia local en
`evidencias/population-api.json`; la conciliación completa está en
`../laboratorio/evidencias/poblacion-ampliada.json`.

La antigua expectativa fija de `verify_demo.py` ya no representa todos los
movimientos actuales: existía una operación adicional fuera de su manifiesto.
Se conservaron esos movimientos y se conciliaron contra el kardex actual; no se
revirtieron datos para recuperar una cantidad histórica esperada.

Se conservaron respaldos privados completos antes y después de la carga. El
respaldo final incluye SQLite, configuración y adjuntos; se verificó integridad
y se mantiene con permisos 0600 dentro del volumen del laboratorio. Las trazas
de errores/reanudaciones se conservan en `enriched-dataset-traces.log`.

El entorno original MariaDB no se modifica. La ampliación sigue siendo parte
del prototipo Docker/WSL y no implica un instalador Windows autónomo.

## Reanudar

Cerrar formularios y ejecutar `Ampliar-Datos.ps1`. Suspende web/worker/scheduler,
respalda y utiliza `enriched-dataset.json` para reanudar por etapas. Conserva los
registros ya guardados. `Poblar-Demo.ps1` deriva a este flujo si existe la ampliación.
Los manifiestos y los datos viven en el volumen privado, fuera de Git.

Durante los lotes de nombres se reutiliza únicamente el esquema en memoria del
proceso de mantenimiento, sin cambiar validaciones ni el código oficial montado
de solo lectura. La aplicación normal conserva su manejo original de cachés.
