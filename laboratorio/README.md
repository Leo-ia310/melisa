# Laboratorio SQLite aislado

Estado 0.2.0: **9/9 casos transaccionales correctos** después de corregir compatibilidad SQL en una copia aislada del adaptador. Electron, restauración y red privada probados. Ver el [informe actual](../desktop/ENTREGA-0.2.0.md); el [informe inicial](INFORME-PRUEBA-TECNICA.md) se conserva como historial.

Proyecto Compose: `melissa-desktop-lab`. Sitio: `melissa-sqlite.localhost`.

Los volúmenes `lab-data` y `lab-queue`, la red y las credenciales son exclusivos del laboratorio. No hay servicio MariaDB ni acceso a la red Docker de MELISA. Solo se comparte la lectura de aplicaciones, entorno Python, runtime Node y assets del volumen `melisa_bench-data`; todos esos montajes son de solo lectura.

El motor real y las pruebas están documentados en `evidencias/`. El sitio MariaDB original no se convierte ni se utiliza para escribir datos de prueba.

Comandos desde `Documentos\Melissa Desktop`:

```powershell
docker compose -f compose.sqlite.yml --profile app up -d --wait --wait-timeout 180
docker compose -f compose.sqlite.yml --profile app ps
docker compose -f compose.sqlite.yml --profile app stop --timeout 60
```

No ejecutar `down -v` ni borrar el laboratorio para ocultar errores. Conservar trazas y resultados, sin incluir credenciales en Git, documentos o registros publicados.

Dirección: http://melissa-sqlite.localhost:8001. Puertos exclusivamente loopback 8001 y 9001. Contraseña de Administrator en `.local/admin-password.txt`; no imprimirla en logs.

La preparación inicial ejecutó `python /opt/lab/prepare.py` y `bash /opt/lab/install.sh` dentro de `dev`, después de crear las credenciales protegidas. No repetir la instalación sobre un sitio parcialmente creado sin inspeccionarlo.

La configuración habitual ya aísla el backend en la red interna y publica una pasarela de destinos fijos en loopback. `compose.offline.yml` es un diagnóstico histórico que también aísla la pasarela e impide el acceso Windows; no se usa en el arranque habitual.
