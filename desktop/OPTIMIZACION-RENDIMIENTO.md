# Rendimiento del escritorio

## Cambios aplicados

- Web servido por Gunicorn 23.0.0, ya disponible en el entorno, en lugar de `bench serve` de desarrollo. Un worker y cuatro hilos para limitar memoria y atender peticiones concurrentes; heartbeat en `/dev/shm` y conexiones persistentes.
- `runtime/python/melisa_wsgi.py` conserva el middleware oficial de Frappe para assets y archivos públicos, el sitio y los controles de autenticación. Sin cambios de diseño, cálculos contables ni fuente original.
- Se pausó el proyecto MariaDB original `melisa`, que funcionaba simultáneamente. Conserva datos, código y volúmenes. Puede volver a iniciarse mediante `Documentos\Melisa\Iniciar-MELISA.bat`; ejecutar ambos entornos aumenta nuevamente el consumo. El lanzador Desktop no detiene automáticamente otros proyectos.

## Mediciones

| Medida | Primera muestra registrada | Muestras posteriores, servidor en funcionamiento |
|---|---:|---:|
| Página /login | 11.77 s | 1.94 s y 0.44 s |
| Cuatro recursos CSS/JS en paralelo | 3.85 s | 0.44 s y 0.12 s |
| API ping | 0.50–0.77 s | 0.10–0.24 s |

Evidencia en `evidencias/performance-baseline.json`, `performance-optimized.json`, `performance-warm-final.json` y `performance-warm-repeat.json`. Son muestras puntuales, no percentiles ni una comparación controlada: entre ellas cambiaron carga del equipo, memoria disponible y estado frío/caliente de las cachés. La muestra inicial tras recrear servicios llegó a 20 s; no se presenta el arranque frío como resuelto.

El equipo tiene aproximadamente 8 GB de RAM. En la primera inspección quedaban unos 500 MB libres y había dos entornos completos activos; navegador y otras aplicaciones también consumen memoria. Los tiempos percibidos pueden variar con esa carga.

## Comprobaciones

- [x] Medición previa y posterior guardada, sin contraseñas ni cookies.
- [x] Compose válido y servicios Desktop saludables.
- [x] 13 comprobaciones de sitio correctas, incluido login real y PDF original de factura.
- [x] Recursos estáticos responden HTTP 200 con el nuevo servidor.
- [x] No se eliminaron datos ni se modificó la lógica contable.

Verificación posterior en `evidencias/verificacion-rendimiento.json`. No se afirma validación completa de concurrencia financiera ni de todos los módulos. La política de red privada, pasarela y protección de credenciales sigue vigente.

## Repetir y revertir

Desde `desktop`, `node test/performance.cjs nombre-muestra` mide ping, login y recursos públicos sin crear documentos. No ejecutar pruebas intensivas mientras se estén registrando operaciones.

Para volver al servidor anterior, cambiar únicamente `web.command` en `compose.sqlite.yml` a `[bench, serve, --port, '8001', --noreload]` y recrear `web` con Compose. Los datos no se modifican. Gunicorn se ejecuta dentro de Linux/Docker; no se instaló Bench nativo en Windows.

Referencias: [servicios oficiales de Frappe](https://docs.frappe.io/framework/user/en/bench/resources/background-services), [assets](https://docs.frappe.io/framework/user/en/basics/static-assets), [configuración de Gunicorn](https://gunicorn.org/reference/settings/).
