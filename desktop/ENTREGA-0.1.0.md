# Entrega 0.1.0 — 22/12/2026

Primer prototipo de MELISA Desktop generado para el equipo actual. El usuario autorizó avanzar con Electron y posponer el defecto conocido de cobros/pagos en SQLite.

## Entregado

- Electron 45.8.2, Windows x64; código propio en `src/`, dependencias fijadas mediante lockfile.
- Ejecutable `dist/MELISA Desktop-win32-x64/MELISA Desktop.exe`, código ASAR y licencias conservadas. Carpeta ejecutable; no instalador independiente ni paquete firmado.
- Acceso directo `Escritorio/MELISA Desktop.lnk` y lanzadores BAT en la carpeta principal.
- Arranque de los servicios locales, espera de disponibilidad, instancia única, menús y cierre controlado.
- Sitio SQLite existente, interfaz original ERPNext y configuración regional conservadas. No se importó ni modificó el sitio MariaDB original.

## Comprobado

| Comprobación | Resultado |
|---|---|
| Pruebas de aislamiento y política de servicios | 4/4 correctas |
| Login Administrator dentro de Electron | Correcto |
| Carga del ERPNext original | Correcta; revisión visual y automatizada |
| PDF de factura solicitado desde Electron | HTTP 200; 14,295 bytes; cabecera %PDF |
| Bloqueo de conexión externa desde la ventana | Correcto |
| Motor real del backend | SQLite; frappe/erpnext/hrms instalados |
| Arranque del ejecutable con servicios detenidos | Correcto; healthcheck en 26.252 segundos |
| Segunda apertura del EXE | Reutiliza la primera instancia |
| Parada explícita desde segunda invocación | Todos los servicios del laboratorio detenidos |
| Volumen persistente tras esa parada | Conservado |

Evidencia automática en `evidencias/electron-smoke.json`, `evidencias/lifecycle.json` y `evidencias/package.json`; captura en `evidencias/desktop.png`. El tiempo de arranque corresponde al equipo actual con el motor Docker ya encendido, no a una máquina limpia.

## Pendientes expresos

La tarea **DESK-001** conserva la corrección de la consulta HAVING incompatible en cobros/pagos. El prototipo mantiene el resultado anterior de SQLite: 8/9 pruebas transaccionales aprobadas. No repetir ni simular cobros exitosos.

Sigue usando Docker/WSL y el volumen de código original montado en solo lectura. No se certificaron aún instalación totalmente offline en Windows limpio, uso de todos los módulos con Windows desconectado, runtime nativo sin Docker/WSL, migración conciliada, restauración completa ni localización legal nicaragüense. Ver `TAREAS-PENDIENTES.md`.

Instrucciones de operación y desarrollo en `README.md`. Usuario `Administrator`; contraseña protegida en `.local/admin-password.txt` de la carpeta principal. Las pruebas dejaron una sesión local ficticia autenticada; cerrar sesión desde el menú de usuario si se necesita pedir credenciales de nuevo.
