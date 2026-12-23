# Plan de implementación de Melissa Desktop

Este documento conserva la planificación inicial. Estado de ejecución actualizado en [MELISA Desktop 0.2.0](desktop/ENTREGA-0.2.0.md).

**Fecha:** 22 de diciembre de 2026  
**Estado:** propuesta técnica; implementación pendiente  
**Destino:** `C:\Users\Maykel\Documents\Melissa Desktop`  
**Base de referencia:** ERPNext 16.64.0, Frappe 16.67.1 y HRMS 16.61.0.

## 1. Resultado que buscamos

Una aplicación Windows que se abra desde un acceso directo, presente el ERP en una ventana Electron y permita trabajar con datos locales SQLite sin conectarse a internet. Debe cubrir contabilidad, inventario, ventas, compras, clientes, proveedores, cobros, pagos, recursos humanos, nómina y reportes.

Se conservarán inicialmente la interfaz y las reglas de negocio de ERPNext. La personalización de MELISA y la localización tributaria y laboral nicaragüense serán trabajos diferenciados. El idioma, país, moneda y zona horaria seguirán siendo español, Nicaragua, NIO y America/Managua.

### Alcance propuesto para la primera versión

- Un equipo Windows x64, un usuario operativo a la vez y una empresa inicial; roles locales de administrador y operador.
- Datos y adjuntos persistentes, impresión, PDF, copias de seguridad y recuperación.
- Instalador completo que pueda utilizarse sin descargar dependencias durante la instalación.
- Operación normal sin nube, licencias en línea, CDN ni conexión permanente.
- Sin sincronización entre computadoras en la primera versión.

Estas son hipótesis de planificación, no restricciones ya acordadas. Multiempresa, varios operadores simultáneos, Windows mínimo y funcionamiento sin Docker/WSL deben confirmarse en la fase 0.

**Objetivo de producto recomendado:** aplicación autónoma sin Docker ni WSL en la computadora del cliente. Su viabilidad exige una prueba específica; no se promete que todo Frappe pueda empaquetarse nativamente en Windows sin adaptaciones.

## 2. Hallazgos que cambian la estrategia

### SQLite ya existe en el Framework instalado

Se verificaron el directorio `frappe/database/sqlite` y la opción `sqlite` de `bench new-site` en la etiqueta exacta **v16.67.1**. No partimos de tener que escribir un adaptador desde cero. Esto tampoco demuestra que cada reporte, migración y flujo de ERPNext y HRMS funcione con ese motor. [Código verificado](https://github.com/frappe/frappe/blob/v16.67.1/frappe/commands/site.py), [adaptador SQLite](https://github.com/frappe/frappe/tree/v16.67.1/frappe/database/sqlite).

### Escritorio, SQLite y ausencia de internet son tres requisitos diferentes

Electron puede mostrar una aplicación servida desde el propio equipo. SQLite almacena datos locales. El backend Python, la validación de documentos, los permisos, los jobs y el programador de Frappe siguen necesitando una solución. La guía oficial de instalación continúa orientada a Linux/macOS y contempla WSL para Windows. [Instalación oficial](https://docs.frappe.io/framework/user/en/installation).

La instalación actual utiliza servicios locales; no depende de una nube para sus operaciones básicas. Aun así, no se ha certificado que todos sus flujos funcionen con la red desconectada. Ese será un criterio de prueba, no una suposición.

### La referencia actual se conservará

El proyecto `Documentos\Melisa` seguirá como referencia MariaDB para comparar resultados. Todas las pruebas SQLite usarán sitios, volúmenes y archivos separados. No se cambiará el motor del sitio existente ni se eliminarán sus datos para experimentar.

## 3. Alternativas y recomendación

| Ruta | Qué entrega | Qué no resuelve | Decisión propuesta |
|---|---|---|---|
| A. Electron sobre el ERP local actual | Ventana de escritorio y operación local manteniendo MariaDB | No cumple SQLite ni elimina servicios existentes | Puente opcional; no es el producto final solicitado |
| B. Electron + Frappe/ERPNext/HRMS + SQLite | Reutiliza backend, validaciones y buena parte de la interfaz | Hay que probar compatibilidad y resolver ejecución de servicios y Windows | **Primera ruta que debemos validar** |
| C. Electron + backend propio + SQLite | Mayor control del instalador y de la operación nativa | Hay que reconstruir mucho del ERP y validar nuevamente la contabilidad | Alternativa si B exige un mantenimiento inviable |

**Recomendación:** empezar por B con una prueba acotada. No realizar una reescritura completa ni prometer un instalador autónomo antes de conocer sus resultados.

Al terminar esa prueba habrá tres salidas posibles: continuar con B nativo; aceptar explícitamente una variante B con runtime Linux local administrado; o presupuestar C como un proyecto distinto. La variante con WSL puede funcionar sin internet, pero debe identificarse como tal y requiere aceptación del usuario. Un fallo al empaquetar Windows no obliga automáticamente a reescribir el ERP.

## 4. Arquitectura propuesta para la ruta B

```mermaid
flowchart TB
    Usuario[Usuario Windows] --> Electron[Electron: ventana y ciclo de vida]
    Electron --> Vista[Renderer: interfaz ERP local]
    Electron --> Gestor[Gestor de procesos y diagnóstico]
    Vista --> API[API Frappe local autenticada]
    Gestor --> API
    API --> Dominio[ERPNext + HRMS: reglas originales]
    Dominio --> SQLite[(SQLite local por sitio)]
    Dominio --> Archivos[Adjuntos y documentos locales]
    Dominio --> Servicios[Cache, colas, scheduler y realtime]
    Gestor --> Servicios
    Gestor --> Backup[Backup y restauración]
```

### Responsabilidades

- **Electron main:** instancia única, ventanas, inicio/cierre de servicios, selección de archivos, impresión y diagnóstico.
- **Renderer:** presentación. Sin acceso directo a SQLite, archivos del sistema o comandos de Windows.
- **Preload:** API mínima y tipada para acciones de escritorio; no exponer un ejecutor de comandos ni IPC genérico.
- **Backend Python:** sigue siendo la autoridad de permisos, validación, contabilización y actualización de existencias.
- **SQLite:** base real del sitio, no un caché que dependa de MariaDB para confirmar documentos.
- **Servicios auxiliares:** Redis, colas, scheduler y realtime se conservan inicialmente mientras se mide su necesidad. Su sustitución se decide con pruebas, no por usar SQLite.

La API HTTP y realtime, si se mantienen, escucharán únicamente en loopback. Electron controlará su arranque, disponibilidad y cierre; el usuario no deberá iniciar manualmente una consola.

### Decisión de empaquetado Windows

En una máquina limpia se probará Python empaquetado, servidor compatible con Windows, bibliotecas nativas, generación PDF y procesos auxiliares. Se auditarán supuestos Unix: rutas, señales, permisos, procesos y scripts. El uso de Gunicorn u otra pieza no disponible nativamente se resolverá mediante un servidor compatible y validado, sin alterar las transacciones del ERP.

No se copiará una carpeta Bench de Linux esperando que sus binarios funcionen en Windows. Tampoco se trasladará automáticamente a Electron el lanzador Node secuencial del entorno actual: Electron tiene sus propios runtimes y ABI. Cualquier módulo nativo se compilará para la versión de Electron elegida. [Módulos nativos](https://www.electronjs.org/docs/latest/tutorial/using-native-node-modules).

## 5. Persistencia y operación SQLite

### Ubicación y propiedad de los datos

Separar código instalado de datos modificables. Dentro de una ubicación local del perfil Windows —definida tras la prueba de empaquetado— habrá base por sitio, adjuntos, configuración, backups y logs. No guardar la base dentro de `Program Files`, del paquete ASAR ni del repositorio Git. Evitar carpetas de red y carpetas sincronizadas automáticamente por servicios de nube.

Un solo backend será propietario de las escrituras. Electron impedirá iniciar dos instancias que compitan por el mismo sitio. Si el backend es Python, no abrir simultáneamente sus tablas desde un segundo ORM de Node.

### Reglas de integridad

- Validar WAL, timeout de bloqueos, checkpoints y política de durabilidad con el adaptador Frappe real. WAL no convierte SQLite en un servidor con múltiples escritores simultáneos. [SQLite WAL](https://www.sqlite.org/wal.html).
- Conservar límites transaccionales: confirmar una factura debe dejar documento, mayor y movimientos relacionados completos, o ninguno.
- Revisar claves y relaciones. Activar/verificar claves foráneas donde existan en el esquema; no sustituir las validaciones de los enlaces dinámicos de Frappe por restricciones improvisadas.
- Auditar la representación de dinero, cantidades, costos y tipos de cambio. `REAL` es aproximado; no basta con declarar una columna `DECIMAL` en SQLite para demostrar exactitud. Mantener las políticas originales y comprobar su persistencia y redondeo con resultados de referencia. [Números en SQLite](https://www.sqlite.org/floatingpoint.html).
- Si la ruta C necesita un nuevo modelo numérico, definir escalas explícitas por magnitud y usar aritmética decimal o enteros escalados; no limitar todos los valores a centavos porque cantidades y costos pueden necesitar más precisión.

### Backups y recuperación

Crear snapshots consistentes con la API de backup de SQLite o el mecanismo oficial comprobado del adaptador. No copiar solo el archivo `.db` mientras hay escrituras WAL. Cada backup incluirá datos, adjuntos, versión del esquema y manifiesto; secretos y claves tendrán tratamiento protegido independiente. [Backup SQLite](https://www.sqlite.org/backup.html).

Habrá copia previa a cada actualización, retención configurable, restauración ensayada y diagnóstico de espacio insuficiente. Una copia en el mismo disco no protege frente a pérdida física del equipo; permitir exportación a una unidad elegida por el usuario.

## 6. Qué significa funcionar sin internet

La prueba decisiva será instalar, arrancar y trabajar en una máquina de prueba con la red desconectada, no solo apagar un servidor remoto.

- Incluir localmente fuentes, iconos, JavaScript, CSS, plantillas y bibliotecas de impresión.
- No descargar Python, Electron, Redis, motores PDF o paquetes al primer inicio del cliente.
- Autenticación y permisos locales; ninguna comprobación periódica en línea que impida entrar.
- Crear y consultar documentos, contabilizar, calcular inventario/nómina y generar reportes/PDF sin red.
- Programar tareas al abrir la aplicación y recuperar las omitidas con reglas explícitas. Una computadora apagada no puede ejecutar el scheduler.
- Jobs financieros con idempotencia: reintentar no debe duplicar asientos, facturas o movimientos.
- Correo, servicios bancarios, tasas externas y futuras integraciones DGI tendrán estado pendiente o función no disponible sin conexión. No simular que fueron enviados o aceptados.
- Actualizaciones mediante paquete completo verificable; búsqueda en línea opcional y sin bloquear el uso diario.

La sincronización entre equipos queda fuera del primer lanzamiento. Si se incorpora después necesitará identificadores globales, resolución de conflictos y reglas para documentos contabilizados; no se resolverá copiando el SQLite entre computadoras.

## 7. Fases, entregables y puntos de decisión

| Fase | Trabajo | Entregable y condición de salida |
|---|---|---|
| 0. Alcance y diagnóstico | Confirmar usuarios/equipos, Windows objetivo, volumen de datos, módulos prioritarios y espacio disponible; inventariar servicios y versiones | Especificación cerrada y matriz de compatibilidad; entorno de prueba separado |
| 1. Prueba Frappe + SQLite | Sitio nuevo con SQLite; instalar ERPNext/HRMS; ejecutar flujos de referencia, reportes, PDF, migraciones y concurrencia controlada | Informe con evidencia por módulo y lista concreta de incompatibilidades; decisión continuar/replantear |
| 2. Prototipo Electron offline | Ventana sobre backend local, arranque/cierre, permisos, instancia única y estado de servicios | Prototipo que abre y conserva datos con la red desconectada; puede usar runtime Linux de laboratorio, claramente identificado |
| 3. Runtime Windows e instalador | Probar ejecución nativa; empaquetar Python/servicios/recursos; login, PDF y tareas de fondo | Instalación y uso offline en Windows limpio; si requiere WSL, decisión explícita antes de continuar |
| 4. Paridad funcional | Cerrar diferencias SQLite en contabilidad, inventario, operaciones comerciales, RRHH, nómina y reportes | Matriz de pruebas completa; ninguna diferencia contable sin explicación y aprobación |
| 5. Migración y recuperación | Exportación lógica, mapeo, conciliación, adjuntos, credenciales, backups y rollback | Ensayo repetible con totales conciliados y restauración comprobada |
| 6. Piloto y distribución | Usuarios de prueba, rendimiento, cierres inesperados, instalador firmado, actualización offline y manuales | Piloto aceptado y versión candidata instalable; licencia y atribuciones incluidas |

**No se cambia el sitio actual durante estas fases.** Las primeras instalaciones usarán datos ficticios. No iniciar la migración definitiva hasta aprobar las fases 1, 3 y 4.

### Punto de decisión después de la fase 1

Continuar reutilizando Frappe solo si se puede instalar el sitio, ejecutar los flujos esenciales y mantener las adaptaciones de compatibilidad acotadas y reproducibles. Si hacen falta cambios profundos en ORM, SQL, scheduler o reglas de negocio, registrar el esfuerzo y evaluar alternativas antes de ampliar el desarrollo.

### Punto de decisión después de la fase 3

Para anunciar el producto como autónomo sin WSL/Docker, una máquina Windows limpia debe instalarlo y operarlo sin esos componentes. Una ventana Electron que abre el ERP existente no cumple ese criterio ni prueba SQLite.

## 8. Orden funcional del producto

1. Empresa, usuarios, roles, configuración regional y plan de cuentas.
2. Clientes, proveedores, artículos, almacenes y saldos iniciales de laboratorio.
3. Compras, ventas, facturación, devoluciones e inventario con contabilidad integrada.
4. Cobros, pagos, cuentas por cobrar/pagar, conciliación y reportes contables.
5. Recursos humanos, calendarios, estructuras salariales y nómina estándar.
6. Herramientas de respaldo, recuperación, mantenimiento y actualización.

No crear un motor contable simplificado para reemplazar el existente de manera silenciosa. Cada adaptación técnica deberá conservar resultados y trazabilidad. La aprobación normativa nicaragüense requerirá un trabajo posterior con un profesional local y fuentes vigentes; las pruebas actuales no la certifican.

## 9. Pruebas y criterios de aceptación

### Referencia disponible hoy

Los archivos de `Documentos\Melisa\docs` sirven como punto de partida de solo lectura. Las pruebas existentes incluyen compra por NIO 1.000, venta por NIO 300, saldo final de 8 unidades, facturas cobradas/pagadas y nómina ficticia de NIO 10.000. Son evidencia del entorno MariaDB; no son evidencia de SQLite.

### Matriz mínima para SQLite y escritorio

| Área | Condición para aprobar |
|---|---|
| Instalación offline | Equipo limpio, sin internet; instalar y abrir sin descargar archivos |
| SQLite real | Registrar motor/versión y ruta local; ninguna conexión a MariaDB durante el ensayo |
| Contabilidad | Débitos = créditos a la precisión definida; mismos asientos y saldos que la referencia |
| Inventario | Compra de 10 y venta de 2 dejan 8; probar devolución, cancelación, fechas retroactivas y valoración |
| Comercial | Facturas, notas de crédito, pagos parciales, cobro/pago total y saldo pendiente correctos |
| Decimales | Fracciones, descuentos, redondeos, costos unitarios y tipos de cambio conservados tras cerrar/abrir |
| RRHH y nómina | Empleados, calendarios y cálculo estándar iguales a la referencia; sin atribuir cumplimiento local |
| Reportes | Mayor, balance, resultados, inventario y antigüedad de saldos conciliados con documentos |
| PDF/impresión | Factura, recibo y nómina legibles con fuentes locales, sin peticiones externas necesarias |
| Concurrencia | Escritura encolada/controlada, reintentos acotados y ninguna duplicación por doble clic o jobs |
| Fallos | Cierre abrupto, reinicio, suspensión, tarea interrumpida y disco lleno sin documentos a medio contabilizar |
| Backup | Restaurar una copia en otra instalación y reconciliar saldos, adjuntos y versiones |
| Actualización | Migración probada sobre copia; si falla, recuperación conjunta de código y datos compatibles |
| Red | API solo loopback; sin autenticación externa necesaria; intentos externos no bloquean operación |

**Metas iniciales de rendimiento a validar, no resultados medidos:** arranque en frío ≤20 segundos; memoria en reposo ≤1,5 GiB; operación habitual ≤2 segundos; reporte de 100.000 movimientos ≤5 segundos en el equipo de referencia. Definir datasets y percentiles en fase 0. Si fallan, ajustar arquitectura o alcance antes de prometer prestaciones.

El equipo actual tiene 8 GB de RAM y poco margen de disco tras instalar el ERP. Antes de compilar Electron y runtimes, medir nuevamente el espacio y reservar un margen de construcción separado; objetivo de planificación: 20–30 GB libres para desarrollo, sujeto a medición. No borrar volúmenes existentes para conseguirlo.

## 10. Seguridad y mantenimiento

Electron usará `contextIsolation`, sandbox y `nodeIntegration: false` para la interfaz, con validación de emisores y argumentos IPC. Se bloquearán navegaciones y ventanas inesperadas y se mantendrán los permisos de negocio en el backend. [Guía oficial de seguridad](https://www.electronjs.org/docs/latest/tutorial/security).

Autenticación local con bibliotecas establecidas, sin contraseñas en el código ni en logs. Permisos del sistema de archivos para los datos y protección de secretos mediante mecanismos del sistema operativo. `safeStorage` protege secretos pequeños; no equivale a cifrar toda la base SQLite. Si se exige cifrado de la base o de backups, seleccionar una solución mantenida y definir recuperación de claves antes de implementarla.

El instalador y los paquetes de actualización deberán firmarse según el canal de distribución. Mantener versiones probadas, inventario de dependencias y ruta de actualización de Electron; operar offline no debe significar quedar indefinidamente sin mantenimiento. Se propone Electron Forge como candidato de empaquetado, condicionado a los runtimes auxiliares que resulte necesario distribuir. [Empaquetado oficial](https://www.electronjs.org/docs/latest/tutorial/application-distribution).

Conservar las licencias, atribuciones y repositorios originales de Frappe, ERPNext, HRMS y dependencias. Registrar cualquier código reutilizado y revisar las obligaciones de distribución antes de publicar el instalador. No asumir que envolver el ERP con Electron cambia sus licencias.

## 11. Migración desde la base actual

1. Inventariar entidades, adjuntos, ejercicios, documentos confirmados/cancelados, usuarios y personalizaciones.
2. Tomar backup completo y fijar las versiones de origen y destino.
3. Crear SQLite nuevo mediante el mecanismo del Framework; no convertir un dump SQL MariaDB con sustituciones de texto.
4. Diseñar exportación/importación lógica con identificadores, enlaces y trazabilidad. Evitar que al importar documentos confirmados se contabilicen por segunda vez. El método exacto se decide y prueba en la fase 5.
5. Reconciliar por empresa, ejercicio y moneda: mayor, balance, CxC, CxP, cantidades, valoración y nómina. Conservar el historial necesario, no solo los saldos finales.
6. Validar adjuntos, series documentales y credenciales sin copiar contraseñas en texto plano ni inventar equivalencia de sesiones.
7. Ensayar rollback. Durante el cambio definitivo habrá una única fuente autorizada para nuevas escrituras y una ventana de corte; conservar el sistema anterior como referencia de solo lectura.

## 12. Estimación y equipo

Estimación preliminar para la **ruta B**, con dos desarrolladores, apoyo parcial de QA y revisión contable funcional:

| Trabajo | Duración orientativa |
|---|---|
| Alcance y diagnóstico | 1–2 semanas |
| Prueba SQLite y decisión | 2–4 semanas |
| Electron y operación offline | 1–2 semanas |
| Runtime nativo Windows e instalador | 4–8 semanas |
| Cierre de paridad funcional | 4–8 semanas |
| Migración, recuperación y piloto | 4–6 semanas |

Orden de magnitud secuencial: **16–30 semanas**, si la reutilización resulta viable. No es una cotización ni una fecha comprometida. No incluye una reescritura completa, certificación normativa, sincronización multi-equipo o funciones nuevas. Reestimar al terminar las fases 1 y 3; si se requiere la ruta C, elaborar un presupuesto y alcance nuevos.

Responsabilidades: un desarrollador para Frappe/SQLite y dominio, otro para Electron/Windows; QA para regresión y recuperación; usuario responsable para alcance y aceptación; profesional contable para revisar reglas y una futura localización.

## 13. Primer incremento concreto

El siguiente trabajo de implementación debe ser un **laboratorio SQLite aislado**, no el instalador final:

- Fijar las mismas etiquetas instaladas y usar un sitio de prueba separado.
- Registrar Python, SQLite efectivo y extensiones utilizadas.
- Instalar ERPNext y HRMS con SQLite y documentar cada fallo reproducible.
- Ejecutar compra → inventario → venta → cobro/pago → mayor → nómina → PDF.
- Comparar los resultados con MariaDB, probar un backup/restauración y redactar la decisión de arquitectura.

Entregable: informe de viabilidad y compatibilidad con pruebas, métricas y estimación revisada. **Este documento no ejecuta ese laboratorio ni autoriza reemplazar la instalación actual.**

## 14. Entregables finales esperados

Instalador offline; código y dependencias versionados; runtimes y licencias incluidos; base y adjuntos locales; migraciones; herramientas de backup/restauración; pruebas automatizadas de regresión; manual de usuario y administrador; instrucciones de desarrollo; diagnóstico sin secretos; matriz de módulos soportados y limitaciones; y una versión de reversión probada.

Las fuentes y el método de verificación de esta propuesta se encuentran en [FUENTES.md](FUENTES.md). Las tareas iniciales están en [BACKLOG.csv](BACKLOG.csv).
