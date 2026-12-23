# Repositorio MELISA ERP

Este repositorio contiene la base web ERP de MELISA, su configuración reproducible, scripts y las aplicaciones oficiales mediante submódulos Git fijados a las versiones instaladas. No contiene Melissa Desktop/Electron, credenciales, bases, backups ni dependencias compiladas.

```bash
git clone --recurse-submodules https://github.com/Leo-ia310/melisa.git
```

Para una copia ya clonada: `git submodule update --init --recursive`.

- `main`: base integrada y reproducible.
- `backend`: línea de desarrollo de servidor y futuras extensiones propias.
- `frontend`: línea de desarrollo de interfaz.

Las tres ramas parten de la misma base completa. Frappe, ERPNext y HRMS integran frontend/backend; no se han cortado sus repositorios ni reescrito sus historiales. Sus licencias y atribuciones se conservan dentro de cada submódulo. Los cambios propios futuros deben desarrollarse en una app `melisa`.

Apps: Frappe 16.67.1, ERPNext 16.64.0, HRMS 16.61.0. Los commits exactos están en los gitlinks del repositorio. Los submódulos Windows son referencias de código; el runtime persistente del entorno existente permanece en el volumen Linux de Docker. El bootstrap descarga las mismas etiquetas oficiales en dicho volumen; no se convirtió Bench en una instalación nativa Windows.

Seguir README.md para instalar y generar las credenciales locales. Los datos no se trasladan por Git. Los resultados funcionales publicados corresponden a la empresa ficticia MELISA Desarrollo, no a una localización fiscal certificada.
