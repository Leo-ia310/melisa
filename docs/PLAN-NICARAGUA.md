# MELISA para Nicaragua: plan de adaptación a la NIIF para las PYMES

28 de diciembre de 2026. Complementa [ANALISIS-ERP.md](ANALISIS-ERP.md). La lógica contable aún no se ha modificado.

**Decisión tomada:** se modifica ERPNext directamente, sin apps aparte.

## 1. Norma

- Base: NIIF para las PYMES, **tercera edición** (IASB, febrero de 2025), vigente para periodos desde el 1 de enero de 2027.
- El CCPN adoptó la norma en 2009-2010. **No se encontró resolución suya sobre la tercera edición**: debe confirmarlo un contador.
- La numeración de secciones de este plan debe cotejarse con el texto oficial antes de programar.

## 2. Qué se conserva

El motor no necesita rediseño.

| Se conserva sin cambios de diseño | Motivo |
|---|---|
| Libro mayor, partida doble, asientos | Es el núcleo y tiene pruebas |
| Facturas de venta y compra, pagos, cuentas por cobrar y pagar | Ciclo completo |
| Conciliación y cuentas bancarias | Completo |
| Multiempresa, multimoneda, revaluación cambiaria | Necesario para córdobas y dólares |
| Centros de costo, dimensiones, presupuestos | Útiles tal como están |
| Ejercicios, periodos y cierre | Completo |
| Activos fijos y depreciación | Base de la sección 17 |
| Motor de informes financieros configurable | Los estados se definen como plantillas |
| Usuarios, permisos, auditoría, impresión | Plataforma Frappe |
| Balanza, libro diario, mayor, antigüedad de saldos | Solo formato y traducción |

| Se conserva y se adapta | Cambio |
|---|---|
| Catálogo de Nicaragua | Corregir tipos, ortografía y asignar categoría a cada cuenta |
| Categorías de cuenta | Ampliar según las partidas de la norma |
| Plantillas de estados | Español, partidas NIIF, gastos sin depender de nombres en inglés |
| Impuestos y retenciones | Cargar los de Nicaragua |
| Valoración de inventario | Quitar **LIFO**, que la norma no permite (sección 13) |
| Formatos de impresión y menús | Formato nacional; ocultar lo no contable |
| Nómina (HRMS) | Añadir Nicaragua junto a las regiones existentes |

| Se construye nuevo | Sección |
|---|---|
| Estado de cambios en el patrimonio | 6 |
| Notas a los estados financieros y políticas | 8, 10 |
| Comparativo obligatorio y juego completo en un solo paquete | 3 |
| Estimación de cuentas incobrables | 11 |
| Valor neto realizable y deterioro | 13, 27 |
| Registro de arrendamientos | 20 |
| Provisiones y contingencias | 21 |
| Impuesto corriente y diferido | 29 |
| Anexos fiscales (DGI, alcaldía) | Legislación local |

Por revisar sección por sección: ingresos de contratos con clientes (23, cambia en la tercera edición), valor razonable (12), beneficios a empleados (28) y conversión de moneda (30).

**Rediseñar** solo la navegación: menús y paneles orientados al contador.

## 3. Cómo se modifica ERPNext

Hecho el 28 de diciembre de 2026:

- ERPNext dejó de ser un submódulo: está en `backend-base/apps/erpnext/` dentro de `Leo-ia310/melisa` (base v16.64.0). Se trabaja directo en `main`.
- `backend-base/compose.override.yml` hace que el ERP web ejecute esa carpeta, y `compose.sqlite.yml` que la lea el escritorio.

| Cambias | Para verlo |
|---|---|
| Python | Reiniciar los contenedores |
| JavaScript o estilos | `bench build --app erpnext` |
| Estructura de un documento (JSON) | `bench migrate` |

Pendiente de probar: una instalación desde cero y el entorno de escritorio. Frappe y HRMS siguen como submódulos.

Se conservan la licencia GPL-3.0 y los créditos; si MELISA se entrega a terceros, se les debe ofrecer el código fuente.

## 4. Fases y criterio de terminado

| Fase | Contenido | Terminada cuando |
|---|---|---|
| 0. Preparación | Repositorio, rama, entorno, respaldo, pruebas base | Un cambio en el código se ve en el ERP |
| 1. Catálogo | Catálogo NIIF, categorías, empresa de prueba, ejercicio 2027 | Ninguna cuenta queda sin categoría |
| 2. Estados | Situación, resultado integral, flujos, patrimonio | Cuadran entre sí y con la balanza |
| 3. Ajustes NIIF | Incobrables, inventario, deterioro, arrendamientos, provisiones, diferido | Cada uno con prueba y ejemplo validado por un contador |
| 4. Notas | Políticas y revelaciones | Juego completo exportable |
| 5. Fiscal | IVA, IR, municipales, anexos | Ejemplos revisados contra formatos oficiales |
| 6. Nómina | INSS, INATEC, IR, prestaciones | Planilla de prueba verificada |
| 7. Interfaz | Menús, roles, impresión | Un contador completa el ciclo sin ayuda |

**Fase 1 hecha (28/12/2026).** Catálogo, cuentas predeterminadas e IVA.

**Fase 2 hecha (28/12/2026).** Situación financiera, resultado integral y flujos de efectivo (plantillas "NIIF PYMES - ...") y el informe "Estado de Cambios en el Patrimonio". Para empresas de Nicaragua los informes de plantilla ignoran los asientos de cierre y calculan el resultado desde ingresos y gastos. Pendiente: revisión en pantalla y por un contador, y las notas (fase 4). Las plantillas estándar de ERPNext no conocen las categorías nuevas: no usarlas con este catálogo.

**Fase 3 construida, sin validar (28/12/2026).** Contabilidad → "Ajustes NIIF": incobrables por antigüedad, inventario a valor neto realizable, provisiones, impuesto diferido y arrendamiento financiero; cada uno propone un asiento en borrador (`erpnext/accounts/niif_ajustes.py`). El deterioro de activos fijos usa "Asset Value Adjustment". LIFO queda bloqueado. Falta para darla por terminada: que un contador valide cada ajuste con un ejemplo real; la numeración de secciones tampoco está cotejada. No incluye las cuotas posteriores del arrendamiento ni su reclasificación entre corto y largo plazo, y el inventario usa existencias y precios actuales.

**Fase 4 construida, sin validar (28/12/2026).** "Notas Estados Financieros" (por empresa y ejercicio) imprime los cuatro estados, las políticas (texto editable) y una nota por categoría con el año anterior. Falta: revisar las políticas sugeridas y las revelaciones que exige la norma; el comparativo de los estados solo aparece si existe el ejercicio anterior.

**Fase 5 construida en parte, sin validar.** Informes "Declaracion Mensual Nicaragua" y "Libro Fiscal Nicaragua"; categorías de retención 2 % (desde C$1,000) y 10 %. Falta: anexos en el formato oficial de la DGI y la alcaldía, IR anual, retenciones de otras clases y confirmar la base del anticipo y del IMI.

**Fase 6 construida, sin validar.** Contabilidad → Planilla → "Configurar planilla": INSS 7 % y 21.5/22.5 %, INATEC 2 %, IR progresivo y provisiones de aguinaldo, vacaciones e indemnización (8.33 %). Probado: salario de C$20,000 → INSS C$1,400, IR C$1,636.67, neto C$16,963.33. Falta: pago de aguinaldo, vacaciones y liquidaciones, horas extra, archivo para el INSS y cálculo del IR con ingresos variables.

**Fuentes de las tasas:** búsquedas del 28/12/2026 en sitios de contabilidad y software; no se consultó ningún texto oficial de la DGI, el INSS ni La Gaceta.

**Interfaz reorganizada al estilo de un sistema de escritorio (28/12/2026).** Barra fija de módulos en el orden de MONICA, pestañas, lista y fila de botones. Se ocultan el menú lateral, el lanzador de aplicaciones y los módulos sin uso contable (Manufactura, Proyectos, CRM, Soporte, Calidad y otros); no se borra código. No se hicieron: facturas en lotes ni etiquetas de productos.

## 5. Pendiente de un contador

Edición aplicable, políticas contables, tasas vigentes, formatos de la DGI y ejemplos reales (sin datos sensibles) para validar.

**Fase 7 en curso (28/12/2026).** Menú principal (`/desk`) y pantallas por módulo (Facturación, Inventario, Clientes, Proveedores, Caja y bancos, Contabilidad) con pestañas, lista y botones; vista simple del formulario de factura. El componente común está en `erpnext/public/js/melisa/modulo.js` y los datos en `erpnext/accounts/melisa.py`. Vista simple en ventas, compras, pagos, asientos, inventario, clientes y proveedores (`public/js/melisa/formularios.js`); formatos "Factura Nicaragua" y "Comprobante de Caja". Pendiente: confirmar con la DGI los requisitos legales de la factura (autorización, pie de imprenta), revisar roles y probar con un contador.
