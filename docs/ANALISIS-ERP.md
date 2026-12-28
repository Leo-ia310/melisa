# Análisis del ERP base de MELISA para un sistema de contabilidad

Fecha: 28 de diciembre de 2026. Alcance: solo el ERP web (`backend-base`, sitio `melisa.localhost`). No incluye Electron ni SQLite.

**Cómo se hizo.** Se leyeron los metadatos y la configuración del sitio instalado (módulos, tipos de documento, reportes, paneles, roles, plan de cuentas). Los accesos de cada panel salen de la base de datos, no de recorrer las pantallas. No se probaron operaciones contables. Las columnas "Uso para MELISA" y las recomendaciones son una propuesta, no datos del sistema.

## 1. Conclusión

- El motor contable está completo: partida doble, plan de cuentas, asientos, facturas, pagos, bancos, activos fijos, presupuestos, cierres y estados financieros, con multiempresa y multimoneda.
- La plantilla es un ERP general. De sus 33 paneles, 5 son contables, 7 aportan datos a la contabilidad según el cliente, 8 son de administración de la plataforma y 13 no tienen relación con contabilidad.
- Falta lo propio de Nicaragua (retenciones, declaraciones) y lo propio de un despacho contable (gestión de clientes, vencimientos, papeles de trabajo).

## 2. Qué trae la plantilla

Tres aplicaciones: **Frappe** v16.67.1 (plataforma), **ERPNext** v16.64.0 (negocio y contabilidad) y **HRMS** v16.61.0 (recursos humanos y nómina).

Licencias: Frappe es MIT; ERPNext y HRMS son GPL-3.0. Conviene revisar las obligaciones de la GPL antes de distribuir MELISA a terceros.

### Módulos

"Documentos" cuenta los tipos de registro principales (sin tablas hijas); "Reportes", los activos.

| App | Módulo | Documentos | Reportes | Uso para MELISA |
|---|---|---:|---:|---|
| ERPNext | Accounts | 92 | 57 | **Núcleo** |
| ERPNext | Assets | 14 | 3 | **Núcleo** |
| ERPNext | Setup | 28 | 0 | Necesario (empresa, monedas, catálogos) |
| ERPNext | Regional, EDI | 6 | 3 | Base para localizar; lo actual es de otros países |
| ERPNext | Bulk Transaction, Utilities | 5 | 1 | Auxiliar |
| ERPNext | Buying | 10 | 10 | Según cliente |
| ERPNext | Selling | 12 | 23 | Según cliente |
| ERPNext | Stock | 45 | 52 | Según cliente (inventario valorado) |
| ERPNext | Projects | 10 | 5 | Opcional (horas facturables del despacho) |
| ERPNext | CRM | 15 | 9 | No contable |
| ERPNext | Manufacturing, Subcontracting | 22 | 24 | No contable |
| ERPNext | Quality, Maintenance, Support | 16 | 6 | No contable |
| ERPNext | Communication, Telephony, Portal, Integrations | 6 | 0 | No contable |
| HRMS | Payroll | 25 | 8 | Según cliente (nómina) |
| HRMS | HR | 81 | 17 | No contable, salvo gastos de empleados |
| Frappe | Core, Desk, Custom, Workflow, Printing, Email, etc. | — | 9 en total | Plataforma |

HRMS y Frappe declaran además varios módulos sin documentos propios (Leaves, Recruitment, Tenure, etc.) que solo agrupan paneles.

**Importante:** HRMS es una app aparte y puede desinstalarse. Stock, Selling y Buying vienen dentro de ERPNext y las facturas dependen de ellos: deben **ocultarse** (perfiles de módulo y roles), no eliminarse.

## 3. Paneles: los 33

### Contables (5)

| Panel | Qué ofrece |
|---|---|
| **Accounting** | El panel principal; reúne casi todo lo del apartado 4 |
| **Invoicing** | Facturación. Sin accesos registrados en la base de datos |
| **Payments** | Pagos y cobros. Sin accesos registrados en la base de datos |
| **Financial Reports** | Estados financieros. Sin accesos registrados en la base de datos |
| **Assets** | Activos fijos y depreciación |

Los tres paneles sin accesos hay que revisarlos en pantalla: la instalación no tiene ningún registro de barra lateral ni de iconos de escritorio.

### Aportan a la contabilidad según el cliente (7)

| Panel | Cuándo se necesita |
|---|---|
| Buying | El cliente lleva órdenes de compra |
| Selling | El cliente lleva cotizaciones y pedidos |
| Stock | El cliente maneja inventario |
| Payroll | Se lleva la nómina |
| Tax & Benefits | Impuestos y beneficios de nómina |
| Expenses | Reembolso de gastos a empleados |
| Projects | Contabilidad por proyecto o control de horas |

Las facturas de venta y de compra pertenecen al módulo contable, así que se puede contabilizar sin usar Buying ni Selling.

### Administración de la plataforma (8)

Home, ERPNext Settings, Users, System, Printing, Email, Integrations, Automation. Se conservan solo para administradores.

### No contables (13): ocultar

CRM, Manufacturing, Quality, Support, Website, Build, Flow, HR Setup, Leaves, Performance, Recruitment, Shift & Attendance, Tenure.

## 4. Funcionalidad contable disponible

| Área | Funciones |
|---|---|
| Estructura | Plan de cuentas jerárquico, centros de costo, dimensiones contables, libros financieros, ejercicios y periodos |
| Registro | Asiento de diario (y plantillas), factura de venta y compra, pago, apertura de saldos, importador de catálogo |
| Cuentas por cobrar y pagar | Términos de pago, solicitudes y órdenes de pago, cartas de cobro (dunning), estados de cuenta, conciliación de pagos |
| Bancos | Cuentas, importación de extractos, transacciones, reglas de conciliación, garantías, cheques |
| Impuestos | Plantillas de venta y compra, impuesto por artículo, categorías y reglas, retenciones configurables |
| Activos fijos | Alta, categorías, calendario de depreciación, revaluación, movimientos, reparación, capitalización |
| Cierre | Periodos contables, comprobante de cierre, revaluación cambiaria, ingresos y gastos diferidos |
| Control | Presupuestos, distribución de centros de costo, salud del libro mayor, reposteo, anulación de conciliaciones |
| Otros | Suscripciones, descuento de facturas, acciones y accionistas, punto de venta |

### Reportes (57 del módulo contable)

| Grupo | Reportes |
|---|---|
| Estados financieros | Balance Sheet, Profit and Loss, Cash Flow, Trial Balance (y simple, por tercero, consolidada), Consolidated Financial Statement, Custom Financial Statement, Financial Ratios |
| Libros | General Ledger, Day Book, Payment Ledger, Account Balance, Voucher-wise Balance, Dimension-wise Accounts Balance |
| Cobrar y pagar | Accounts Receivable y Payable (detalle, resumen, consolidado), Customer y Supplier Ledger Summary |
| Registros | Sales Register, Purchase Register y sus variantes por artículo |
| Bancos | Bank Reconciliation Statement, Bank Clearance Summary |
| Gestión | Budget Variance, Gross Profit, Profitability Analysis, Deferred Revenue and Expense |
| Fiscal | Tax Withholding Details, TDS Computation Summary (terminología de India) |

Además hay tableros de Accounts, Payments y Asset, y formatos de impresión para estados financieros, libros, confirmaciones de saldo, comprobantes y facturas.

### Poco útil para un contador en Nicaragua

UAE VAT 201, South Africa VAT, IRS 1099, VAT Audit Report (Sudáfrica), registro de factura electrónica italiano (está desactivado), punto de venta y fidelización, gestión de acciones (salvo que se use), Plaid (bancos extranjeros).

## 5. Estado actual de la instalación

| Aspecto | Estado |
|---|---|
| Empresa | MELISA Desarrollo, Nicaragua, córdoba (NIO), idioma español |
| Plan de cuentas | **Standard, en inglés** (96 cuentas) |
| Impuestos | Una plantilla de IVA al 15 % |
| Ejercicio fiscal | **Solo 2026** |
| Centros de costo | 2 |
| Retenciones, tasas de cambio, términos de pago, libros financieros, dimensiones | Sin configurar |
| Datos | Sin clientes, proveedores, artículos ni asientos |

### Acciones inmediatas

1. **Crear el ejercicio fiscal 2027.** Sin él, desde el 1 de enero no se podrá contabilizar en fechas de 2027.
2. **Usar el catálogo de Nicaragua.** ERPNext ya trae "Nicaragua - Catálogo de Cuentas" (227 cuentas y grupos, en español) y la empresa no lo usa. Como no hay asientos, ahora es el momento: crear la empresa de nuevo con ese catálogo.

## 6. Lo que falta

### Localización de Nicaragua

- ERPNext no incluye módulo regional para Nicaragua.
- Retenciones en la fuente (IR) e impuestos municipales: el mecanismo existe, pero no hay categorías cargadas.
- Declaraciones y anexos para la DGI: no hay reportes.
- Numeración y formatos de factura según la DGI: sin definir.
- Nómina: no hay estructuras salariales ni tablas de IR; solo cuatro componentes genéricos. INSS e INATEC no están.
- Tipo de cambio oficial del BCN: sin carga configurada.

Las tasas y requisitos legales debe confirmarlos un contador antes de programarlos.

### Funciones de despacho contable

No se encontró entre los módulos nada para:

- cartera de clientes del despacho con estado de cada contabilidad;
- calendario de vencimientos y obligaciones por cliente;
- recepción de comprobantes enviados por el cliente;
- lista de tareas de cierre mensual y papeles de trabajo;
- cobro de honorarios ligado a esas tareas (se podría armar con Projects y suscripciones).

### Otros

- El rol **Auditor** solo lee 16 tipos de documento; hay que comprobar que le basten.
- El reporte "Day Book" no tiene traducción al español. No se revisó la calidad del resto de traducciones.

## 7. Propuesta de alcance

**Decisión previa: cómo separar a los clientes del despacho.**

| Opción | A favor | En contra |
|---|---|---|
| Una empresa por cliente en un sitio | Simple; ya soportado; vista global | Terceros, artículos y usuarios se comparten; exige permisos estrictos |
| Un sitio por cliente | Aislamiento real de datos | Más mantenimiento; la vista global hay que construirla |

**Fases sugeridas:**

1. **Base:** catálogo nicaragüense, ejercicio 2027, IVA y retenciones, roles de contador y auxiliar.
2. **Simplificación:** perfil de módulos que muestre solo lo contable.
3. **Validación:** ciclo completo con datos ficticios (compra, venta, pago, conciliación, cierre, estados).
4. **Localización:** reportes fiscales y formatos.
5. **Despacho:** las funciones del apartado 6, en una app propia de Frappe, sin modificar ERPNext.
