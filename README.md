# Melissa Desktop — plan de implementación

**Datos ampliados:** [nombres naturales, empleados y datos comerciales adicionales](desktop/DATOS-AMPLIADOS-2026-12-29.md).
El sitio de desarrollo contiene 41 empleados, 301 clientes y 456 artículos;
su estado actual se verifica con `verify_population.py`.

**Repositorio de trabajo compartido: MELISA Desktop (Electron + ERP + SQLite).** Ver [COLABORACION.md](COLABORACION.md) para clonar, preparar otra computadora y trabajar en las ramas `main`, `backend` y `frontend`.

Documento preparado el **22 de diciembre de 2026**.

**Implementación activa:** [MELISA Desktop 0.2.0](desktop/README.md), escritorio Electron sobre SQLite. Ejecutable para este equipo; Docker/WSL sigue siendo necesario.

**Actualización 29/12/2026:** [logo temporal, recuperación del punto de venta,
rendimiento, español y 1.000 documentos ficticios conciliados](desktop/MEJORAS-2026-12-29.md).
Tras actualizar el código del repositorio, ejecutar `Actualizar-Codigo-Desktop.ps1`
para refrescar la copia de ejecución Linux.

**Actualización 0.2.0:** [9/9 pruebas SQLite, recuperación de backup y backend aislado de internet](desktop/ENTREGA-0.2.0.md). El defecto de cobros/pagos ya se corrigió. El paquete completo con backend independiente está bloqueado por espacio disponible (2–3 GiB; se solicitaron 20 GiB para construcción y restauración de prueba).

Objetivo: convertir la base ERPNext de MELISA en una aplicación de escritorio con **Electron**, almacenamiento **SQLite** y operación diaria **sin internet**.

## Documentos

- [Plan de implementación](PLAN-DE-IMPLEMENTACION.md): arquitectura, alternativas, fases, estimaciones y criterios de aceptación.
- [Backlog priorizado](BACKLOG.csv): trabajo pendiente y condiciones para considerar terminada cada tarea.
- [Fuentes verificadas](FUENTES.md): documentación oficial y código de la versión instalada.
- [Informe SQLite inicial](laboratorio/INFORME-PRUEBA-TECNICA.md): historial de la incompatibilidad que se corrigió en 0.2.0.

## Decisión principal

Frappe **16.67.1 ya contiene un adaptador SQLite** y permite seleccionar `--db-type sqlite`. Las tres aplicaciones se instalan y los casos transaccionales de referencia pasan 9/9 con la adaptación de compatibilidad de 0.2.0. La validación exhaustiva y el empaquetado nativo Windows **siguen pendientes**.

Electron proporciona la ventana de escritorio; no sustituye por sí mismo el servidor Python, las tareas de fondo o la base de datos. El plan distingue trabajar sin internet de funcionar sin Docker/WSL.

Esta carpeta contiene la planificación, el [laboratorio SQLite](laboratorio/README.md) y el [prototipo Electron](desktop/README.md). El laboratorio usa datos ficticios, volúmenes separados y código de referencia montado en solo lectura. Sus credenciales están en `.local`, excluidas de Git y restringidas al usuario de Windows y SYSTEM. La instalación existente en `Documentos\Melisa` permanece separada.
