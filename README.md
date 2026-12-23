# MELISA — base de desarrollo ERPNext

## Estado real

Instalado y probado: ERPNext, Frappe Framework y Frappe HR funcionan en un entorno local persistente de desarrollo. URL: <http://melisa.localhost:8000>.

Empresa ficticia autorizada: **MELISA Desarrollo**. Configuracion: espanol, Nicaragua, NIO y America/Managua. Las pruebas y versiones reales estan en `docs/PRUEBAS.md` y `docs/ESTADO-INSTALADO.json`.

WSL se actualizo desde el instalador oficial de Microsoft. No fue necesario reiniciar Windows. No se personalizaron el diseno ni la logica contable de los proyectos.

## Computadora revisada

- Windows 10 Pro 22H2, compilacion 19045, x64; virtualizacion detectada.
- RAM: 7.91 GiB. Disco C: aproximadamente 18 GiB libres al preparar el proyecto.
- Git 2.51.1.windows.1; cliente Docker 29.2.1; Compose 5.1.0.
- WSL 3.0.5.0, kernel 6.18.58.1-1; Docker usa su propia distribucion WSL2. La distribucion preexistente del usuario se conserva sin cambios.
- No se eliminan ni se modifican distribuciones WSL ajenas al proyecto.

## Versiones instaladas

| Componente | Version |
|---|---|
| Frappe Framework | 16.67.1 |
| ERPNext | 16.64.0 |
| Frappe HR / HRMS | 16.61.0 |
| Python | 3.14.11 |
| Node.js | 26.15.1 LTS |
| MariaDB | 11.8.10 |
| Redis | 7.2.17 |
| Bench / Yarn | 5.32.0 / 1.22.22 |
| wkhtmltopdf | 0.12.6.1 con Qt modificado |
| Frappe Docker consultado | fb59606e4559f37d12cea0e140e149550b2f7d5e |

Las imagenes oficiales estan fijadas por digest en compose.yml. La imagen base incluye Node 24; el entorno usa Node 26.15.1 LTS oficial, verificado mediante SHA256 y conservado en el volumen Linux. Frappe declara Node >=24. En este equipo aparecieron fallos nativos de V8 durante compilaciones; el lanzador `scripts/node-sequential.sh` ejecuta Node con `--single-threaded`, 2 GiB de heap y paralelismo limitado. Estos ajustes tambien se aplican a las consolas de desarrollo.

ERPNext exige Frappe >=16.60,<17. HRMS exige Frappe >=16.60,<17 y ERPNext >=16.50,<17. Las etiquetas elegidas satisfacen estas restricciones. Las versiones efectivas estan registradas en docs/ESTADO-INSTALADO.json. La imagen oficial `frappe/bench` incluye compiladores, Git, Python, Node, Yarn, cliente MariaDB, wkhtmltopdf con Qt modificado y Chromium. No se instalan estos componentes directamente en Windows.

Fuentes oficiales:

- [Instalacion Frappe](https://docs.frappe.io/framework/user/en/installation).
- [Desarrollo con Frappe Docker](https://frappe.github.io/frappe_docker/05-development/01-development.html).
- [ERPNext 16.64.0](https://github.com/frappe/erpnext/releases/tag/v16.64.0).
- [Frappe 16.67.1](https://github.com/frappe/frappe/releases/tag/v16.67.1).
- [HRMS 16.61.0](https://github.com/frappe/hrms/releases/tag/v16.61.0).
- [Requisitos Docker para Windows](https://docs.docker.com/desktop/setup/install/windows-install/).
- [WSL oficial Microsoft](https://github.com/microsoft/WSL/releases/tag/3.0.5).
- [Versiones LTS oficiales de Node.js](https://nodejs.org/en/about/previous-releases).

## Arquitectura

```mermaid
flowchart LR
  BAT[Scripts Windows] --> Docker[Docker Desktop / WSL2]
  Browser[Navegador local] --> Web[Web :8000 + Socket.IO :9000]
  Docker --> Web
  Web --> Apps[Frappe + ERPNext + HRMS]
  Apps --> DB[(MariaDB)]
  Apps --> Redis[(Redis)]
  Worker[Worker + Scheduler] --> Redis
  Worker --> DB
  Code[(Volumen Bench: codigo y sitios)] --- Apps
  Code --- Worker
```

Se adapta el entorno oficial de desarrollo `frappe/bench`, sin utilizar `pwd.yml` de demostracion. Todos los procesos comparten el mismo Bench persistente en Linux. Cada servicio tiene su propio proceso: web, Socket.IO, worker (colas short/default/long), scheduler. Redis cache es efimero por naturaleza; la cola usa AOF persistente. MariaDB y Bench tienen volumenes independientes.

Solo se publican `127.0.0.1:8000` (web) y `127.0.0.1:9000` (Socket.IO). MariaDB y Redis son internos. No se configura tunel, router, dominio publico ni acceso remoto.

Volumenes Docker del proyecto `melisa`:

- `melisa_bench-data`: repositorios, entorno Python, dependencias frontend, sitios, ficheros y logs.
- `melisa_mariadb-data`: base de datos.
- `melisa_redis-queue-data`: tareas en cola.

Los volumenes sobreviven a reinicios de contenedores y Windows. Se verifico la conservacion de las facturas, saldos, inventario y configuracion despues de cerrar Docker Desktop y WSL y arrancar con el BAT; ver docs/PERSISTENCIA.json. No se reinicio Windows. `restart: unless-stopped` reactiva servicios cuando el motor vuelve a arrancar; un servicio detenido manualmente se inicia con el BAT. **No ejecutar `docker compose down -v`, `docker volume prune` ni reset de fabrica de Docker.** Persistencia no sustituye una copia de seguridad.

## Estructura

```text
Melisa/                       # Carpeta Documentos/MELISA (Windows no distingue mayusculas)
  compose.yml                 # Servicios propios de desarrollo
  config/versions.json        # Versiones objetivo
  scripts/                    # Instalacion y control
  upstream/frappe_docker/     # Clon oficial, licencia e historial conservados
  .local/                     # Secretos, backups y registros privados; excluidos de Git
  docs/                       # Evidencia y pruebas
  *-MELISA.bat                # Accesos Windows
```

El codigo esta en `/workspace/development/frappe-bench/apps` dentro del volumen Linux. El runtime adicional esta en `/workspace/development/runtime`. Esto conserva permisos y enlaces simbolicos. Se puede editar con VS Code conectado a `melisa-dev-1` o con `docker compose exec dev bash`. Dentro de la consola usar `cd /workspace/development/frappe-bench`. El directorio `development` del host no contiene el Bench.

## Comandos Windows

Desde esta carpeta. Iniciar-MELISA arranca Docker Desktop si hace falta y espera a que la web responda:

```powershell
.\Instalar-MELISA.bat
.\Iniciar-MELISA.bat
.\Detener-MELISA.bat
.\Reiniciar-MELISA.bat
.\Estado-MELISA.bat
docker compose exec dev bash
docker compose --profile app logs --tail 100
```

El instalador se detiene ante errores; no borra Bench ni bases de datos para reintentar. Si Bench queda incompleto, revisar el error y repararlo antes de repetir. No ejecutar dos instalaciones simultaneamente.

## Acceso y secretos

Usuario: `Administrator`. La clave aleatoria esta en `.local/admin-password.txt`, protegida mediante ACL de Windows para tu usuario y SYSTEM. Hay otra clave independiente para MariaDB. Abrir el archivo local con el Bloc de notas al iniciar sesion; no compartirlo. No se imprimen las claves en respuestas ni se incluyen en Git. Se comprobo que no aparecen en el registro de instalacion. No compartir `.local`, configuraciones de sitios ni backups.

Las claves tambien son accesibles a administradores del host y del motor Docker; el aislamiento de desarrollo no protege frente a quien ya controle Windows. Los contenedores reciben los secretos necesarios localmente. No usar credenciales de demostracion.

## Configuracion regional y configuracion empresarial

El asistente oficial se completo con espanol (`es`), Nicaragua, NIO, `America/Managua`, plan de cuentas estandar y empresa **MELISA Desarrollo**. El scheduler esta activo. Los clientes, proveedor, articulo, empleado, facturas y nomina rotulados PRUEBA son ficticios y no tienen validez fiscal. El calendario de prueba define domingos de descanso; no representa los feriados legales de Nicaragua. La localizacion fiscal y laboral nicaraguense sera una fase posterior. No se configuro RUC ni una empresa real.

## Desarrollo

Dentro del contenedor:

```bash
cd /workspace/development/frappe-bench
bench version
bench --site melisa.localhost list-apps
bench new-app melisa
bench --site melisa.localhost install-app melisa
bench --site melisa.localhost migrate
bench build --app melisa
bench --site melisa.localhost backup --with-files
```

Crear la app propia solo al comenzar la personalizacion. Conservar licencias, origen e historial; crear una rama propia antes de editar cada repositorio. Se recupero el historial de commits y etiquetas: Frappe 61.311 commits, ERPNext 68.103 y HRMS 10.629 en sus historiales de lanzamiento. Los blobs de versiones antiguas se descargan bajo demanda mediante Git partial clone; el codigo del lanzamiento instalado esta completo localmente. HEAD sigue en las etiquetas elegidas. Yarn actualizo automaticamente `islands/yarn.lock` en ERPNext y HRMS; no hay cambios de logica ni diseno. No actualizar etiquetas ni ejecutar `bench update` sin backup y comprobacion de compatibilidad. Para reconstruccion de assets en vivo: `docker compose --profile watch up -d watch`. Reiniciar web despues de cambios Python; usar `Reiniciar-MELISA.bat`.

Se creo un backup con base de datos, configuracion y archivos publicos/privados. Hay una copia protegida fuera de Docker en `.local/backups/`. Para nuevos backups usar el comando anterior y copiarlos fuera del volumen. Probar la restauracion en un sitio separado antes de utilizar el sistema con datos reales. Nunca versionar backups o `site_config.json`.

## Licencias

Frappe Framework y Frappe Docker: MIT. ERPNext y HRMS: GPL-3.0 segun sus repositorios oficiales. Conservar los archivos de licencia y atribuciones. La futura distribucion de modificaciones debe respetar las condiciones de cada proyecto. Esta fase no modifica el diseno ni la logica contable.
