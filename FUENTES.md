# Fuentes y evidencia técnica

Revisadas el **22 de diciembre de 2026**. Las páginas generales pueden evolucionar; el código del Framework se consultó en la etiqueta instalada.

## Base actual

- `C:\Users\Maykel\Documents\Melisa\README.md`.
- `C:\Users\Maykel\Documents\Melisa\docs\ESTADO-INSTALADO.json`.
- `C:\Users\Maykel\Documents\Melisa\docs\TRANSACCIONES.json`.

Se leyeron metadatos y resultados de prueba. No se consultaron ni copiaron credenciales, dumps de la base o archivos privados.

## Frappe y SQLite

1. [Código de comandos de sitio, v16.67.1](https://github.com/frappe/frappe/blob/v16.67.1/frappe/commands/site.py). La opción de motor incluye mariadb, postgres y sqlite. La presencia de esa opción se verificó en el código publicado, no se dedujo de una guía antigua.
2. [Adaptador SQLite, v16.67.1](https://github.com/frappe/frappe/tree/v16.67.1/frappe/database/sqlite). Se verificó el listado mediante la API oficial de GitHub: contiene database.py, schema.py, setup_db.py, compatibility.py y otros archivos.
3. [API oficial de GitHub usada para verificar el directorio](https://api.github.com/repos/frappe/frappe/contents/frappe/database/sqlite?ref=v16.67.1).
4. [Instalación del Framework](https://docs.frappe.io/framework/user/en/installation). Documenta dependencias y plataformas; no demuestra un instalador nativo Windows del producto propuesto.
5. [Arquitectura de Frappe](https://docs.frappe.io/framework/user/en/basics/architecture). Sirve para inventariar procesos, no para suponer que SQLite elimina los demás servicios.

**Conclusión comprobada:** existe soporte SQLite en el Framework de la versión instalada. **Pendiente de comprobar:** instalación y paridad completa de ERPNext 16.64.0 y HRMS 16.61.0 con ese motor, y su distribución nativa Windows.

Actualización posterior a la ejecución: la instalación de las tres apps sí se completó. Pasaron ocho de nueve pruebas transaccionales; cobros/pagos fallaron por una cláusula HAVING incompatible. Ver el [informe y sus evidencias](laboratorio/INFORME-PRUEBA-TECNICA.md). Paridad completa y distribución nativa siguen pendientes.

## Electron

6. [Modelo de procesos](https://www.electronjs.org/docs/latest/tutorial/process-model).
7. [Seguridad](https://www.electronjs.org/docs/latest/tutorial/security).
8. [Módulos nativos y ABI](https://www.electronjs.org/docs/latest/tutorial/using-native-node-modules).
9. [Empaquetado y distribución](https://www.electronjs.org/docs/latest/tutorial/application-distribution).
10. [safeStorage](https://www.electronjs.org/docs/latest/api/safe-storage). Protección de secretos pequeños; no se presenta como cifrado integral de SQLite.

No se fijó una versión concreta de Electron: deberá elegirse una versión estable mantenida y registrar sus runtimes al iniciar el prototipo. No debe confundirse el Node de Electron con el Node del Bench actual.

## SQLite

11. [Usos apropiados](https://www.sqlite.org/whentouse.html): base de la propuesta monoequipo y de la evaluación de concurrencia.
12. [WAL](https://www.sqlite.org/wal.html): concurrencia, checkpoints y requisitos de los archivos auxiliares.
13. [Backup consistente](https://www.sqlite.org/backup.html).
14. [Representación numérica](https://www.sqlite.org/floatingpoint.html).
15. [Claves foráneas](https://www.sqlite.org/foreignkeys.html).

Las metas de rendimiento, fases y estimaciones del plan son propuestas de ingeniería propias. No son garantías de estos proveedores ni pruebas ya realizadas.
