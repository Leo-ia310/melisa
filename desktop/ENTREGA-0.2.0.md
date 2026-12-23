# MELISA Desktop 0.2.0 — avances y bloqueo de distribución

22/12/2026. Esta versión cierra fallos funcionales y mejora el escritorio local. **El instalador completo con backend independiente todavía no está construido ni probado.**

## Cambios comprobados

| Área | Resultado |
|---|---|
| Flujos principales SQLite | **9/9 correctos**; compra C$1,000, venta C$300, cobro C$300, pago C$1,000, saldos cero, inventario 8 y libro mayor 15 filas |
| Nómina estándar ficticia | C$10,000; sin localización normativa |
| Compatibilidad SQL | CTE con HAVING no agregado normalizada; IF traducido a IIF; FORCE INDEX de MariaDB retirado; sin tocar cálculos ni valores vinculados |
| Pruebas del adaptador | 6 correctas: positivos/negativos/nulos, límites, parámetros, exclusión de otros HAVING, condicionales e índices |
| Decimales y pagos parciales | Venta y compra de C$102.49; pago C$25.25 deja C$77.24; pago total deja cero |
| Cancelaciones | Cancelar pagos restaura C$102.49; cancelar las facturas deja sus asientos activos en cero |
| Restauración | Base, configuración y adjuntos público/privado restaurados en otro sitio; integridad ok; login y lectura HTTP correctos; origen no modificado |
| Exportación de backup Windows | Archivo completo con checksum verificado y DACL restringida al usuario actual y SYSTEM; ninguna contraseña en registros |
| Electron | 9 comprobaciones correctas: aislamiento, login, interfaz, PDF, bloqueo externo, realtime, backend sin ruta externa, redes privadas y SQLite real |
| Pruebas Node | 7 correctas, incluida recuperación de servicios tras fallo de backup y proxy bidireccional |
| Reportes adicionales | Pérdidas/ganancias: ingresos 300, gastos 200, beneficio 100; balance: activos 2,100 = pasivo 0 + patrimonio 2,000 + beneficio provisional 100; CxC/CxP sin saldos; existencias 8 y valor 800 |
| Gráfico de pérdidas/ganancias | Recuperado y verificado visualmente tras adaptar FORCE INDEX; sin cambiar el diseño |

Evidencias: `../laboratorio/evidencias/transacciones-corregidas.json`, `pagos-decimales-cancelaciones.json`, `restauracion-completa.json`, `sqlite-corregido.json`; `evidencias/electron-smoke.json` y `evidencias/backup-export.json`. El resultado de la versión 0.1 (8/9) se conserva como historial y queda superado por estos casos.

Los cinco reportes adicionales están registrados en `../laboratorio/evidencias/reportes-financieros.json`. La copia del archivo original se verificó por hash contra el volumen de referencia: `../laboratorio/evidencias/original-sin-cambios.json`. El ciclo del ejecutable 0.2 pasó en `evidencias/lifecycle.json` (healthcheck en 17.602 segundos en este equipo, con Docker ya encendido).

La adaptación está en `../runtime/python/melisa_sqlite.py`. Una copia versionada del adaptador SQLite se monta en solo lectura sobre el archivo del laboratorio. `../runtime/frappe-sqlite/PROVENANCE.json` registra origen, versión y hashes; la licencia original se conserva. El volumen y los repositorios originales no se modifican. No se omitieron validaciones ni se alteraron fórmulas o asientos para aprobar las pruebas.

## Operación sin salida a internet

Web, workers, scheduler, SQLite y Redis están exclusivamente en una red Docker interna. La pasarela `../runtime/gateway.cjs` une la interfaz local con destinos fijos web/realtime; solo publica 127.0.0.1:8001 y 127.0.0.1:9001. No ofrece proxy abierto ni CONNECT.

Las conexiones externas de prueba desde el backend devolvieron ENETUNREACH, mientras Windows/Electron mantuvieron login, interfaz, PDF y realtime. La ventana Electron también bloquea solicitudes externas. Windows no fue desconectado físicamente de internet. No se ha probado una instalación limpia offline con todos los componentes incluidos.

## Copias de seguridad

Archivo → Crear copia de seguridad permite exportar una copia completa. Durante la copia se suspenden temporalmente web, worker y scheduler para obtener base y archivos consistentes; los servicios se restablecen incluso si la copia falla. La operación conserva los datos y puede tardar. Guardar cambios de formularios antes de usarla.

El backup incluye configuración sensible: el archivo exportado recibe permisos exclusivos del usuario de Windows y SYSTEM. No sobrescribe archivos existentes. Se verifican integridad y checksum; no se afirma cifrado del archivo. Se ensayó la restauración en un sitio nuevo, sin sobrescribir el origen. Los respaldos necesitan las mismas versiones de aplicaciones y compatibilidad SQL para restaurarse.

## Qué falta para completar el producto

1. Separar y empaquetar el backend con todos sus recursos, eliminando la dependencia del volumen del proyecto original.
2. Construir el instalador y probar instalación, arranque y recuperación sin descargas en un entorno independiente.
3. Completar pruebas de concurrencia, cortes abruptos, migraciones, devoluciones y demás módulos; los casos anteriores no certifican toda la aplicación.
4. La ejecución actual sigue necesitando Docker/WSL. Un runtime Windows sin esos componentes no se ha implementado ni certificado.

## Bloqueo medido: espacio de trabajo

Solo hay unos 2–3 GiB libres en C: y ninguna otra unidad con capacidad. El runtime de referencia ocupa aproximadamente 4.4 GiB de apps (con dependencias e historial), 1.5 GiB de entorno Python y 233 MiB de Node/recursos, además de la imagen base de 923 MB. La construcción, el archivo offline y su restauración independiente necesitan copias adicionales.

Se solicitó al usuario liberar **20 GiB de espacio de trabajo** o conectar otra unidad. No se borraron datos, repositorios, volúmenes ni archivos ajenos para conseguir espacio. La comprobación repetible es:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\desktop\scripts\Preflight-Distribution.ps1
```

Resultado registrado en `evidencias/distribution-preflight.json`. Esta reserva es la condición de construcción planificada; no es el tamaño final del instalador. La distribución completa permanece pendiente, sin presentarla como terminada.
