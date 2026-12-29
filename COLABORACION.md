# Trabajar juntos en MELISA Desktop

Este es el proyecto Electron + backend Frappe/ERPNext/HRMS + SQLite, no solo el ERP web. `main`, `backend` y `frontend` parten de la misma versión integrada; frontend incluye Electron y backend incluye configuración, adaptaciones SQL y servicios. No se separan artificialmente las aplicaciones originales de Frappe.

```bash
git clone --recurse-submodules https://github.com/Leo-ia310/melisa.git
cd melisa
git switch frontend
# o: git switch backend
```

Crear ramas de trabajo desde la correspondiente y revisar los cambios mediante PR a `main`. Las ramas compartidas son `main`, `backend` y `frontend`, todas para MELISA Desktop.

## Preparación en otra computadora Windows

Requiere Docker Desktop/WSL2, Git y Node >=22.12. El instalador independiente no está terminado. Git no incluye imágenes Docker, ejecutables generados, node_modules, datos, archivos privados ni contraseñas.

1. Ejecutar `backend-base\Instalar-MELISA.bat`: prepara el runtime Linux y el volumen `melisa_bench-data` con las versiones oficiales fijadas. Puede requerir descargas, permisos o reinicio según el equipo. No ejecutar sobre volúmenes ajenos ni reemplazar una instalación existente sin revisarla.
2. Desde la raíz ejecutar `powershell -NoProfile -ExecutionPolicy Bypass -File .\Preparar-Desktop.ps1`. Genera una contraseña exclusiva protegida, prepara Bench y crea el sitio SQLite ficticio. No utilizar datos empresariales reales.
3. Dentro de `desktop`: `npm.cmd ci`, `node node_modules/electron/install.js`, `npm.cmd test` y `npm.cmd start`.
4. Para generar la carpeta ejecutable: `npm.cmd run package`. En desarrollo `npm.cmd start` no necesita el EXE compilado.

La URL del backend Desktop es http://melissa-sqlite.localhost:8001. Usuario Administrator; contraseña en `.local/admin-password.txt` de ESTA computadora. Nunca enviar ese archivo por Git ni compartir las credenciales de Maykel. La preparación de otra máquina se documenta aquí pero todavía debe validarse en esa máquina limpia.

`backend-base` contiene los scripts del ERP base y las referencias oficiales como submódulos. El bootstrap descarga las etiquetas fijadas al volumen Linux; las fuentes e historial oficiales se conservan. Desktop usa ese código de referencia en solo lectura y sus propios datos/credenciales. Cuando no se utilice el ERP base web, detener sus servicios para no duplicar consumo de memoria.

Los resultados 9/9 y los reportes descritos en los documentos corresponden al equipo de desarrollo; los archivos de evidencia y datos no se suben. Ejecutar pruebas solo sobre la empresa ficticia MELISA Desarrollo. Ver AGENTS.md y desktop/README.md antes de modificar.

## Información ficticia compartida

El repositorio incluye los nombres, reglas y scripts de generación de la
información agregada, además de manuales y un resumen de conciliación en
`laboratorio/datos/`. No contiene la base SQLite, credenciales ni respaldos.

En otra instalación Desktop ya preparada, ejecutar `Ampliar-Datos.ps1` desde la
raíz. Si falta el conjunto inicial, lo crea antes de ampliar personal, compras,
ventas, contactos, bancos y logística. La carga usa datos ficticios de 2026 y
puede tardar varios minutos; cierra formularios antes de ejecutarla. Conserva
manifiestos para reanudar. El ensayo completo publicado corresponde al equipo
de desarrollo; la preparación en una máquina limpia sigue pendiente de prueba.

Los registros adicionales introducidos manualmente en esta computadora no se
trasladan por `git pull`; los datos generados se recrean mediante los scripts.

## Código ERPNext

Actualización Desktop del 29/12/2026: después de traer cambios de código, cerrar
formularios y ejecutar `./Actualizar-Codigo-Desktop.ps1`. Copia las fuentes del
repositorio (solo lectura) al volumen privado Linux, conserva los bundles base,
respalda, migra el sitio SQLite y aplica marca/idioma. El arranque normal reutiliza
esa copia: no recorre miles de archivos de Windows en cada apertura. No ejecutar
el comando de migración del sitio MariaDB original para actualizar Desktop.

`backend-base/apps/erpnext` es código propio dentro de este repositorio (base v16.64.0), no un submódulo. Los contenedores ejecutan esa carpeta. Si ya tenías un clon anterior y `git pull` se detiene por esa carpeta, mueve o renombra `backend-base/apps/erpnext` y repite el pull. Los archivos compilados (`public/dist`) no están en Git: tras clonar o cambiar JavaScript, ejecuta `bench build --app erpnext`.
