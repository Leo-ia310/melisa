# Manual de uso de MELISA Desktop

El manual completo está en `../../output/pdf/MELISA-Manual-de-uso.pdf`. Su catálogo complementario está en `../../output/pdf/MELISA-Catalogo-completo.html`; se abre en el navegador sin internet y permite buscar por nombre, módulo y campos.

La ampliación conserva la guía inicial, incorpora 41 apartados de orientación y procedimientos y añade seis anexos. El catálogo incluye 599 tipos de formulario principales, 430 tipos de fila, 228 reportes, 33 espacios de trabajo y 25 páginas especiales cotejados con el registro del sitio de prueba. Son definiciones registradas, no procesos certificados para producción.

## Fuentes editables

- `MANUAL-BASICO.md`: copia conservada de la guía inicial.
- `GUIA-MODULOS.md`: procedimientos ampliados por módulo.
- `INVENTARIO-FUNCIONES.json`: metadatos exportados de fuentes y cotejados con el registro del sitio, sin registros empresariales ni credenciales.
- `MANUAL-DE-USO.md`: versión consolidada generada, con catálogo completo.
- `generar_manual_completo.py`: genera PDF, HTML y Markdown consolidado usando únicamente los archivos anteriores.

## Cómo se obtuvo el inventario

`inventariar_funciones.py` se ejecutó por entrada estándar en el servicio `dev` del proyecto `melissa-desktop-lab`, siempre con `docker compose -f compose.sqlite.yml` desde la raíz. Leyó definiciones de las aplicaciones montadas en solo lectura y consultó únicamente los nombres registrados de DocType, Report, Workspace y Page. La conexión se cerró con rollback. No creó documentos, no leyó valores de configuración privada y no ejecutó pruebas transaccionales.

La exportación excluye campos Password y contenido de elementos HTML y botones. No exporta valores de fichas, empleados, cuentas de usuario, documentos, contraseñas ni tokens. Los campos de referencia se toman de definiciones estándar; personalizaciones, condiciones y permisos efectivos pueden modificar la interfaz.

## Validación de los archivos

`verificar_catalogo.cjs` comprueba el buscador generado con el texto de las 1315 fichas, búsquedas con y sin tildes, varias palabras, búsqueda sin resultados y limpieza del filtro.

`verificar_manual.py` verifica las 1315 fichas HTML, ausencia de recursos externos, ausencia de páginas vacías y límites de texto del PDF. Renderiza todas las páginas para revisión visual. El generador comprueba además la presencia de los 1257 nombres de formularios, reportes y tablas de filas en el texto final, e incorpora índice y marcadores por módulo.

La validación documental no certifica todos los módulos del ERP. Los casos transaccionales comprobados y pendientes siguen siendo los de `../ENTREGA-0.2.0.md` y `../TAREAS-PENDIENTES.md`. No se cambió la aplicación, la red, los permisos ni la base de datos para preparar el manual.
