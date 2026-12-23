# Resultado de la prueba SQLite

**Informe histórico inicial.** La [versión 0.2](../desktop/ENTREGA-0.2.0.md) corrigió las incompatibilidades y obtuvo 9/9 casos transaccionales, junto con restauración integral de sitio y adjuntos. Las observaciones siguientes describen la prueba anterior a esa corrección.

22 de diciembre de 2026. **Viabilidad parcial; todavía no sustituye la base MariaDB de MELISA.** Se instalaron las tres aplicaciones oficiales sobre SQLite, sin modificar su código ni sus reglas contables. Ocho de nueve pruebas transaccionales pasaron. Electron no fue instalado ni implementado.

## Entorno

| Componente | Versión / configuración |
|---|---|
| Frappe | 16.67.1 |
| ERPNext | 16.64.0 |
| HRMS | 16.61.0 |
| SQLite | 3.46.1, journal WAL, integrity_check `ok` |
| Python | 3.14.11 |
| Node reutilizado | 26.15.1; lanzador existente `--single-threaded` |
| Redis | 7.2; imagen fijada por digest |
| Región | es / Nicaragua / NIO / America/Managua |

El [instalador oficial SQLite](https://github.com/frappe/frappe/blob/v16.67.1/frappe/database/sqlite/setup_db.py) advierte que este soporte es experimental. El laboratorio conserva Docker/WSL, Python, Redis, web, Socket.IO, worker y scheduler.

Proyecto Compose: `melissa-desktop-lab`; volumen persistente: `melissa-desktop-lab_lab-data`. No hay MariaDB en el laboratorio. Apps, entorno Python, Node y assets se comparten desde el volumen original mediante montajes de solo lectura. Este laboratorio depende de conservar ese volumen; no es una distribución independiente. Los datos y credenciales son propios y separados.

## Pruebas transaccionales

| Prueba | Resultado |
|---|---|
| Cliente, proveedor y artículo ficticios | Correcta |
| Compra de 10 unidades a C$100 | C$1,000; asiento balanceado |
| Venta de 2 unidades a C$150 | C$300; asiento balanceado |
| Asiento de prueba | C$2,000; correcto |
| Cobros y pagos | Falló; no se validó la cancelación de saldos |
| Existencias | 8 unidades |
| Libro mayor | 11 filas, 15 columnas |
| Recursos humanos | Empleado ficticio creado |
| Nómina de ejemplo | Bruto y neto C$10,000 |

[Resultados completos](evidencias/transacciones.json). La referencia MariaDB tenía saldos finales cero y 15 filas de libro mayor. Aquí siguen pendientes C$300 por cobrar y C$1,000 por pagar: no hay paridad completa. La nómina de ejemplo no incluye obligaciones legales nicaragüenses.

También pasaron las 13 comprobaciones del [sitio](evidencias/verificacion-offline.json): apps, metadatos/permisos/consultas por módulo, región, login HTTP real y PDF original de factura de 14,295 bytes. La comprobación de metadatos de «Cobros y pagos» no es transaccional y no invalida el fallo anterior. Se conservó el [PDF](evidencias/factura-prueba.pdf).

El [worker ejecutó una tarea real](evidencias/worker.json). El scheduler se habilitó y su proceso arrancó; no se certificó cada trabajo programado ni toda la interfaz.

## Bloqueador

`sqlite3.OperationalError: HAVING clause on a non-aggregate query` al insertar Payment Entry y validar las referencias de saldos pendientes. La [traza completa](evidencias/fallo-cobros-pagos.txt) llega a `erpnext/accounts/utils.py`, `QueryPaymentLedger.query_for_outstanding`, ejecución en línea 2681. La consulta exterior de las CTE añade `.having(...)` en líneas 2663–2671 sin agregación exterior compatible con SQLite.

El caso combinado se detiene en el primer cobro; el pago posterior al proveedor no quedó validado. No se omitió esa validación ni se alteró la consulta para forzar el resultado. Resolverlo requiere una corrección de compatibilidad SQL con pruebas de equivalencia y validación de ambas direcciones de pago.

## Persistencia, respaldo y red

- Se apagaron y recrearon los contenedores conservando volúmenes. Facturas, saldos, existencias y nómina resultaron idénticos [antes](evidencias/antes-reinicio.json) y [después](evidencias/despues-reinicio.json). [Comparación](evidencias/persistencia.json). No se reinició Windows.
- Se hizo una copia consistente mediante `sqlite3.Connection.backup` y se abrió de forma independiente: integridad `ok`, una empresa, una compra, una venta y una nómina. [Resultado](evidencias/backup.json). La copia permanece dentro del volumen con permisos restringidos. No se probó restauración completa de sitio/adjuntos/configuración ni recuperación ante corte abrupto.
- Se recreó la red Docker con `internal: true`: conexiones externas de prueba rechazadas con `ENETUNREACH`; API, autenticación y PDF siguieron funcionando entre contenedores. [Resultado](evidencias/red-sin-internet.json). Windows conservó su conexión a internet.
- En esa red interna Docker Desktop impidió acceder al puerto publicado desde Windows. Se conservó `compose.offline.yml` para repetir la prueba del backend y se restauró la red normal para uso local. No demuestra todavía una experiencia completa de escritorio sin conexión.

## Acceso y comandos

URL: http://melissa-sqlite.localhost:8001. Usuario `Administrator`. Contraseña aleatoria en `Documentos\Melissa Desktop\.local\admin-password.txt`, protegida mediante ACL para el usuario actual y SYSTEM, excluida de Git. Abrirla localmente con un editor; no pegarla en chats ni terminales compartidas. Es distinta de la contraseña del MELISA original.

Tras restaurar la red normal, Windows recibió HTTP 200 en la [página de acceso](evidencias/acceso-windows.json) y la API devolvió `pong`. Todos los [recursos de la página](evidencias/assets.json) respondieron 200. La apertura automática del navegador mediante `Start-Process` fue rechazada por la política de ejecución, sin motivo adicional indicado; no se realizó una revisión visual del navegador.

Desde `Documentos\Melissa Desktop`:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\laboratorio\Laboratorio-SQLite.ps1 Estado
powershell -NoProfile -ExecutionPolicy Bypass -File .\laboratorio\Laboratorio-SQLite.ps1 Iniciar
powershell -NoProfile -ExecutionPolicy Bypass -File .\laboratorio\Laboratorio-SQLite.ps1 Detener
```

`Probar` repite pruebas con datos ficticios y termina con error si detecta un fallo; no es de solo lectura. Nunca usar `down -v`.

## Decisión

Mantener MELISA sobre MariaDB como base funcional. SQLite tiene un bloqueador reproducible y no puede darse por terminado.

Antes de Electron: corregir la compatibilidad de cobros/pagos en una copia de desarrollo aislada, validar ambas direcciones, repetir saldos/libro mayor y añadir casos de decimales, concurrencia, migraciones y restauración completa. Después evaluar empaquetado nativo Windows y el prototipo Electron cuando el usuario lo indique. Electron por sí solo no resuelve esta consulta ni elimina Docker/WSL.
