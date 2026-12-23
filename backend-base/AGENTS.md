# Instrucciones para trabajar en MELISA

## Objetivo y estado

Base local persistente instalada para desarrollar MELISA sobre ERPNext, Frappe y HRMS. Consultar README.md, docs/PRUEBAS.md y docs/ESTADO-INSTALADO.json. WSL 3.0.5.0 y Docker funcionan. Las aplicaciones y sus pruebas transaccionales, login, PDF y worker fueron verificadas. Distinguir las pruebas realizadas de la futura localizacion legal nicaraguense.

## Arquitectura y archivos

- Windows controla Docker Linux mediante Compose; no instalar Bench nativo en Windows.
- compose.yml usa la imagen oficial de desarrollo frappe/bench y volumen Linux `melisa_bench-data` para `/workspace/development`.
- MariaDB 11.8, Redis 7.2, procesos web/socketio/worker/scheduler separados; watch opcional.
- Versiones: Frappe 16.67.1, ERPNext 16.64.0, HRMS 16.61.0; Python 3.14.11, Node 26.15.1 LTS, Yarn 1.22.22. Node oficial esta en el volumen runtime. Su lanzador usa --single-threaded por fallos nativos observados con las tareas de fondo de V8. Mantener el lanzador y PATH definidos; no volver al Node 24 base de la imagen sin comprobar compilaciones.
- scripts/bootstrap.sh instala; scripts/MELISA.ps1 controla servicios desde BAT.
- upstream/frappe_docker es el clon oficial de referencia. Conservar su licencia e historial.
- .local y volumenes contienen credenciales y datos. Nunca leer secretos hacia logs, commits o respuestas.

## Reglas de desarrollo

1. Primero completar instalacion y pruebas, sin alterar interfaz ni logica contable originales.
2. Usar una app propia `melisa` para futuras extensiones. No crear datos empresariales reales sin datos proporcionados.
3. Mantener servicios publicados solo en loopback. No exponer MariaDB ni Redis.
4. No eliminar volumenes, directorios Bench o distribuciones WSL para resolver fallos.
5. Conservar origen, etiquetas e historial de apps oficiales; no reescribirlos ni quitar atribuciones. Recuperar historial completo de clones superficiales cuando corresponda.
6. Confirmar compatibilidad en pyproject.toml y documentacion oficial antes de cambiar versiones. Fijar digests de imagenes y versiones reales al finalizar instalacion.
7. Verificar codigos de salida y registrar pruebas con evidencia. No confundir carga de pantallas con pruebas transaccionales completas.
8. El usuario autorizo expresamente la empresa «MELISA Desarrollo» con datos de prueba. Los scripts de pruebas transaccionales pueden crear documentos ficticios claramente rotulados en esa empresa. Nunca ejecutar estas pruebas contra una empresa real.
9. Configuracion regional: es / Nicaragua / NIO / America/Managua. No implica localizacion fiscal o laboral certificada.

## Comandos

Desde Windows: Instalar-MELISA.bat, Iniciar-MELISA.bat, Detener-MELISA.bat, Reiniciar-MELISA.bat, Estado-MELISA.bat.

Consola: `docker compose exec dev bash`, luego `cd /workspace/development/frappe-bench`.

Validacion: `docker compose config --quiet`, `bench version`, `bench --site melisa.localhost list-apps`, `bench doctor`, endpoint ping, login de administrador y pruebas funcionales por modulo. Comprobar generacion PDF, ejecucion de tareas y persistencia despues de reiniciar servicios. Hacer backup antes de migraciones y probar restauracion.

## Mantenimiento del entorno

WSL ya fue actualizado con firma Microsoft valida y salida 0, sin reinicio. El MSI descargado fue retirado para liberar espacio; Actualizar-WSL.ps1 lo descarga de nuevo desde Microsoft si hace falta. No reiniciar Windows automaticamente. No limpiar caches mientras Yarn/uv esten instalando. Los volcados de fallos de Node pueden ocupar varios GiB en Temp/wsl-crashes; no borrar archivos ajenos al proyecto. Vigilar el espacio libre.
