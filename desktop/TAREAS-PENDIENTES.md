# Trabajo pendiente de MELISA Desktop

El usuario autorizó iniciar Electron el 22/12/2026 y luego pidió completar el trabajo. En 0.2.0 se corrigieron las incompatibilidades iniciales y se verificaron los casos detallados en el informe. El paquete independiente aún no está completo.

| ID | Prioridad | Tarea | Aceptación |
|---|---|---|---|
| DESK-001 | Hecho para casos de referencia | HAVING e IF adaptados para SQLite | Cobro C$300 y pago C$1,000; saldos cero; mayor 15 filas; compra/venta con decimales, parcial y cancelación probados |
| DESK-002 | P0 producto final | Probar y seleccionar runtime independiente Windows | Instalar en equipo limpio y trabajar sin dependencias previamente instaladas; si usa Docker/WSL, decisión explícita y documentada |
| DESK-003 | P0 producto final | Instalador y operación totalmente offline | Instalación, arranque, documentos y PDF con Windows desconectado; sin descargas iniciales |
| DESK-004 | Parcial | Restauración integral probada; migración pendiente | Base/configuración/adjuntos recuperados con login HTTP en otro sitio; migración desde MariaDB no realizada |
| DESK-005 | Parcial | Regresión funcional ampliada | Decimales, parciales, cancelaciones y cinco reportes conciliados; devoluciones, concurrencia y cortes abruptos siguen pendientes |
| DESK-006 | P1 distribución | Firma, actualización y licencias del backend distribuido | Instalador verificable, actualización recuperable y fuentes/avisos exigidos disponibles |

Evidencia de DESK-001: `../laboratorio/evidencias/fallo-cobros-pagos.txt`. No saltar validaciones contables ni marcar el defecto como resuelto por envolver el ERP en Electron.
