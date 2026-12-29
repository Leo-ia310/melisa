# Melissa Desktop

Ampliación adicional autorizada el 29/12/2026: leer
`desktop/DATOS-AMPLIADOS-2026-12-29.md`. Se sustituyeron etiquetas DEMO por nombres
naturales manteniendo el origen ficticio en el manifiesto privado y el historial.
Hay 41 empleados y otros 1.000 documentos comerciales, además de asistencias,
nóminas, logística y activos. Usar `Ampliar-Datos.ps1` para reanudar y
`verify_population.py` para conciliar el estado actual. `verify_demo.py` conserva
expectativas históricas que ya no incluyen operaciones posteriores; nunca borrar
o revertir movimientos para recuperar aquellas cantidades. Se conservan respaldos,
manifiestos y trazas de la ampliación.

Actualización 29/12/2026: leer `desktop/MEJORAS-2026-12-29.md`. ERPNext propio
se ejecuta desde una copia privada en el volumen Linux, montada de solo lectura;
tras traer cambios usar `Actualizar-Codigo-Desktop.ps1` para refrescarla.
Se recuperaron los bundles base, el inicio directo, el logo temporal y el idioma
español. El usuario autorizó 1.000 documentos ficticios, 200 clientes y 300
productos en MELISA Desarrollo; manifiesto idempotente y conciliación conservados.
No interpretar los totales de las antiguas pruebas como los saldos actuales de
esta empresa: ahora contiene también la demostración. `Poblar-Demo.ps1` reserva
una ventana de mantenimiento; no correr la carga masiva con escrituras web.

Esta carpeta contiene el plan y la prueba técnica SQLite autorizada. No comenzar Electron hasta entregar la evidencia y recibir la indicación del usuario.

Actualización: el usuario autorizó expresamente iniciar Electron tras recibir el resultado 8/9 y posponer la corrección de cobros/pagos. Se permite avanzar con el prototipo manteniendo ese defecto documentado. No confundir el prototipo Docker/WSL con el producto nativo independiente.

Estado 0.2.0: el usuario pidió completar el trabajo; SQL de cobros/pagos corregido en una copia del adaptador y módulo propio de compatibilidad bajo `runtime/`, sin modificar el volumen original. Referencia 9/9, pagos parciales/decimales/cancelaciones y restauración de sitio/adjuntos probados. Backend solo en red `backend` interna; `gateway` publica loopback. Respaldos exportados con DACL privada. Leer `desktop/ENTREGA-0.2.0.md`. Distribución completa bloqueada por 2–3 GiB libres; se solicitó al usuario liberar/conectar 20 GiB y la pregunta sigue pendiente. No afirmar que el instalador autónomo está completo.

- Leer `README.md`, `PLAN-DE-IMPLEMENTACION.md` y `laboratorio/README.md`.
- El proyecto Docker es `melissa-desktop-lab`, definido por `compose.sqlite.yml`. Usar siempre `-f compose.sqlite.yml` desde esta carpeta.
- Mantener separado el proyecto original `Documentos/Melisa`. No ejecutar sus pruebas transaccionales ni modificar su base para esta investigación.
- Las apps, el entorno Python, los assets de referencia y Node se comparten exclusivamente mediante montajes de solo lectura. No cambiar estos montajes a escritura para resolver incompatibilidades.
- Nunca borrar volúmenes, bases o directorios Bench para ocultar fallos. Conservar resultados y trazas.
- Las credenciales están en `.local`, excluidas de Git y protegidas mediante ACL. No mostrarlas en terminales, informes ni respuestas.
- Solo datos ficticios de `MELISA Desarrollo`. No importar datos reales.
- Puertos exclusivamente `127.0.0.1:8001` y `127.0.0.1:9001`; no publicar Redis ni bases.
- SQLite es experimental en esta versión. Instalación, metadatos, pruebas transaccionales, recuperación, operación sin internet y empaquetado nativo son verificaciones distintas. No declarar éxito de una por resultados de otra.
- Conservar licencias, atribuciones e historial de los proyectos oficiales. No modificar lógica contable para hacer pasar pruebas.
- La prueba usa Docker/WSL y servicios Python/Redis. No implica que exista una aplicación Electron ni un instalador Windows sin Docker.

Rendimiento: `web` usa Gunicorn 23.0.0 con `melisa_wsgi:application` (middleware estático oficial, un worker/cuatro hilos). Ver `desktop/OPTIMIZACION-RENDIMIENTO.md`. El proyecto original `melisa` fue pausado para reducir la carga simultánea, sin borrar datos; no reiniciarlo automáticamente ni alterar sus archivos para optimizar Desktop. Medir antes/después y no atribuir muestras frías/calientes a un porcentaje garantizado de mejora.
