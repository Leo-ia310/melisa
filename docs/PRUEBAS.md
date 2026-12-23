# Pruebas de MELISA

Fecha: 21 de diciembre de 2026. Empresa ficticia autorizada: **MELISA Desarrollo**.

## Resultados funcionales

| Prueba | Resultado observado |
|---|---|
| Login | Administrator autenticado por HTTP; identidad comprobada con get_logged_user |
| Contabilidad | Asientos de compra y venta equilibrados; asiento de prueba NIO 2.000 |
| Clientes y proveedores | Cliente y proveedor PRUEBA-MELISA creados |
| Compras | ACC-PINV-2026-00001 confirmada: 10 unidades a NIO 100, total NIO 1.000 |
| Ventas / facturacion | ACC-SINV-2026-00001 confirmada: 2 unidades a NIO 150, total NIO 300 |
| Inventario | 10 unidades recibidas, 2 vendidas, existencia final 8 |
| Cuentas por cobrar y pagar | Dos Payment Entry confirmados; ambas facturas con saldo cero |
| Recursos humanos | Empleado ficticio HR-EMP-00001 creado |
| Nomina | Salary Structure y Assignment confirmados; comprobante Sal Slip/HR-EMP-00001/00001, bruto NIO 10.000 |
| Reportes | General Ledger ejecutado: 15 columnas y 15 filas |
| PDF | Factura original descargada por HTTP, encabezado PDF valido, 14.294 bytes |
| Idioma y region | es / Nicaragua / NIO / America/Managua |
| Worker | Tarea real enviada a cola short y completada con estado finished |
| Scheduler | bench doctor informa estado activo y un worker online |
| Servicios | Ocho servicios en ejecucion; MariaDB y web con healthcheck correcto |
| Socket.IO | Handshake HTTP 200 tras el ultimo arranque |
| Exposicion de red | Puertos 8000 y 9000 escuchando exclusivamente en 127.0.0.1 |
| Credenciales | ACL Windows para usuario actual y SYSTEM; site_config.json modo 0600; contrasenas ausentes del registro de instalacion |
| Backup | Base, configuracion y archivos publicos/privados guardados y copiados a .local/backups/ |

La nomina es una prueba del motor estandar, sin deducciones legales nicaraguenses. El calendario de ejemplo solo define domingos de descanso. Las facturas y asientos son ficticios y no tienen validez fiscal. No se certifica cumplimiento tributario o laboral de Nicaragua.

## Evidencia

- [Versiones, commits y configuracion real](ESTADO-INSTALADO.json).
- [Pruebas transaccionales](TRANSACCIONES.json).
- [Login, permisos, region y PDF](VERIFICACION.json).
- [Ejecucion de worker](WORKER.json).
- [Factura PDF de prueba](Factura-PRUEBA-MELISA.pdf).

Las comprobaciones de metadatos y permisos complementan las transacciones. No se afirma haber probado cada reporte, flujo de aprobacion o escenario de todos los modulos.

## Persistencia

Prueba aprobada: se detuvieron los contenedores, se cerro Docker Desktop y WSL, y se arranco de nuevo mediante Iniciar-MELISA.bat. Permanecieron iguales los commits, versiones, aplicaciones instaladas, configuracion regional, facturas, saldos cero y existencia de 8 unidades. Evidencia: [PERSISTENCIA.json](PERSISTENCIA.json). No se reinicio Windows.

Se ejecuto Detener-MELISA.bat y se comprobo el arranque automatico de Docker y la espera de la web en Iniciar-MELISA.bat. Estado-MELISA comparte el controlador PowerShell probado, que devuelve servicios activos y pong. La pantalla de acceso en espanol se observo en Chrome en http://melisa.localhost:8000/.

Con autorizacion administrativa se compacto el disco virtual detenido mediante DiskPart. Salida 0, de 16.991.125.504 a 14.417.920.000 bytes: se recuperaron 2.573.205.504 bytes. La copia de seguridad se conservo fuera de Docker. No se borraron volumenes ni se modifico la distribucion WSL preexistente del usuario.

Tras la compactacion se volvio a arrancar MELISA: ocho servicios activos, ping pong, Socket.IO HTTP 200 y las ocho comparaciones de persistencia aprobadas. Quedaron aproximadamente 4,5 GiB libres en Windows. Resultado agregado: 9/9 pruebas transaccionales y 13/13 verificaciones generales aprobadas.

## Entorno e incidencias resueltas

Windows 10 Pro 19045 x64, 8 GB RAM, Git Windows 2.51.1, Docker Desktop 4.65.0, Docker Engine 29.2.1 y Compose 5.1.0. WSL antiguo impedia arrancar Docker: se instalo WSL 3.0.5.0 desde Microsoft, firma valida, salida 0 y sin reinicio.

Durante la instalacion se reparo una cache de Yarn y se resolvieron fallos nativos de V8 usando Node 26.15.1 LTS con lanzador secuencial. Se completaron las compilaciones oficiales sin cambiar el diseno o la logica contable. La generacion PDF se configuro con wkhtmltopdf 0.12.6.1 y Qt modificado.

Se conservaron las etiquetas originales y el historial de commits. Los blobs historicos se descargan bajo demanda. Yarn actualizo automaticamente islands/yarn.lock en ERPNext y HRMS; estos son los unicos cambios rastreados en esos repositorios.
