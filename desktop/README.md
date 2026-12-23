# MELISA Desktop 0.2.0

Se aplicó una [optimización de rendimiento](OPTIMIZACION-RENDIMIENTO.md): servidor Gunicorn de un worker/cuatro hilos y pausa del entorno original duplicado. Consultar las mediciones y sus límites; el arranque frío aún puede tardar.

Prototipo Windows x64 con Electron 45.8.2 sobre el sitio SQLite de MELISA. Mantiene la interfaz y reglas originales de ERPNext/Frappe/HRMS. **Requiere el Docker/WSL instalado y el volumen de código del proyecto original. No es todavía un instalador autónomo para otra computadora.**

[Entrega y resultados de la versión 0.1.0](ENTREGA-0.1.0.md).

**Estado actual:** [avances de 0.2.0 y bloqueo de distribución](ENTREGA-0.2.0.md). Los flujos SQLite de referencia ya pasan 9/9, incluidos cobros/pagos. La red privada tiene acceso desde Windows mediante una pasarela de destinos fijos. El instalador completo sigue pendiente por falta de espacio para construir y probar el backend independiente.

El defecto inicial de cobros/pagos fue corregido en una capa de compatibilidad SQLite aislada y verificado con pagos totales, parciales, decimales y cancelaciones. Quedan [tareas pendientes](TAREAS-PENDIENTES.md) de distribución y validación. No usar este prototipo con datos reales ni considerarlo una localización fiscal nicaragüense.

## Uso

Desde `Documentos\Melissa Desktop`, abrir `Iniciar-Melissa-Desktop.bat` o el acceso directo MELISA Desktop. El ejecutable está en `desktop\dist\MELISA Desktop-win32-x64\MELISA Desktop.exe`. Mantener completa esa carpeta y dentro del proyecto; sus DLL y recursos son necesarios.

Electron inicia Docker Desktop si el motor no responde, levanta únicamente el proyecto `melissa-desktop-lab`, espera su healthcheck y abre ERPNext. No instala ni descarga componentes durante el arranque normal si las imágenes y volúmenes actuales siguen presentes. Si falta Docker o se eliminaron los recursos de laboratorio, no es posible arrancar offline.

Usuario `Administrator`; contraseña en `.local\admin-password.txt` de la carpeta principal, excluida de Git. Leerla localmente con un editor, sin pegarla en chats. La sesión se conserva entre aperturas; cerrar sesión desde el menú de usuario para pedir credenciales nuevamente. Las pruebas de desarrollo pueden dejar autenticada la sesión ficticia.

Cerrar la ventana detiene los servicios que inició esta instancia. Los que ya estaban activos se conservan. Para detenerlos todos: Archivo → Detener servicios de escritorio y salir, o `Detener-Melissa-Desktop.bat`. `Estado-Melissa-Desktop.bat` muestra su estado. Ninguna de esas acciones elimina datos o volúmenes. Una segunda apertura enfoca la ventana existente.

## Arquitectura y seguridad

- Proceso principal: `src/main.cjs`. Ventana, instancia única, menús nativos, impresión y cierre.
- Gestor local: `src/backend.cjs`. Invoca Docker sin shell y sin mostrar ventanas de consola; todos los comandos Compose fijan `compose.sqlite.yml` y el perfil `app`.
- Renderer: interfaz original servida desde `http://melissa-sqlite.localhost:8001`, con sandbox, aislamiento de contexto, Node desactivado y sin preload/IPC privilegiado. No accede directamente a SQLite ni a archivos del equipo.
- Recursos y navegación: solo ERP local y realtime en 9001; conexiones externas bloqueadas en Electron, permisos de cámara/micrófono/ubicación rechazados, sin apertura automática de ejecutables descargados.
- Backend: Frappe 16.67.1, ERPNext 16.64.0, HRMS 16.61.0, Python 3.14.11, SQLite 3.46.1 y Redis 7.2. Datos persistentes en `melissa-desktop-lab_lab-data`; sesiones Electron en `%APPDATA%\MELISA Desktop`.
- La interfaz se mantiene original. No se modificaron las fuentes oficiales ni el sitio MariaDB de referencia.

El backend está en una red Docker interna sin salida a internet. Una pasarela con destinos fijos mantiene el acceso Windows en loopback, incluido realtime. La instalación completa y el uso de todos los módulos con Windows físicamente desconectado siguen pendientes.

## Desarrollo

Node de desarrollo Windows: 22.23.4; npm 11.8.0. No confundirlo con el Node integrado en Electron ni con el Node del Bench Linux. Versiones directas fijadas en `package.json`, árbol exacto en `package-lock.json`.

```powershell
cd "C:\Users\Maykel\Documents\Melissa Desktop\desktop"
npm.cmd ci --no-audit --no-fund
node node_modules/electron/install.js
npm.cmd test
npm.cmd run test:desktop
npm.cmd start
```

`test:desktop` inicia sesión mediante la contraseña local protegida, verifica UI/aislamiento/PDF/SQLite y guarda evidencia sin contraseña ni cookies. Solo para la empresa ficticia. No crea nuevas facturas.

```powershell
npm.cmd run package
npm.cmd run test:lifecycle
```

El empaquetador genera una carpeta ejecutable Windows, con código ASAR y licencias de Electron. `test:lifecycle` detiene primero el laboratorio, prueba arranque del ejecutable, segunda instancia y parada explícita; conserva volúmenes y no afecta el proyecto MariaDB original. Ejecutarlo cuando nadie esté usando el laboratorio. El paquete no está firmado; no es un instalador MSI/NSIS ni incluye los servicios Linux.

El empaquetador no sobrescribe una compilación existente. Antes de recompilar, conservar la anterior moviéndola manualmente a otra carpeta de versión después de cerrar la aplicación. No borrar datos de Bench ni volúmenes para construir el frontend.

## Evidencia y límites

`evidencias/electron-smoke.json` contiene versiones efectivas y resultados. `evidencias/desktop.png` muestra la ventana original sin cambios de diseño. `evidencias/lifecycle.json` registra el ciclo del ejecutable. `evidencias/package.json` identifica la compilación.

SQLite aprobó **9/9 pruebas transaccionales** después de la adaptación; los saldos ficticios quedaron en cero. La versión 0.2 añade pruebas de pagos parciales/cancelaciones, restauración y backup exportado a Windows. Ver [informe actual](ENTREGA-0.2.0.md) y [tareas pendientes](TAREAS-PENDIENTES.md). No se migraron los datos del sitio MariaDB.

Fuentes oficiales: [versión estable de Electron](https://releases.electronjs.org/?channel=stable), [instalación](https://www.electronjs.org/docs/latest/tutorial/installation), [seguridad](https://www.electronjs.org/docs/latest/tutorial/security). Atribuciones en [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
