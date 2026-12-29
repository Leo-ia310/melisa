{% include "erpnext/public/js/melisa/modulo.js" %}
{% include "erpnext/public/js/melisa/ajustes.js" %}

melisa.pagina("contabilidad", "Contabilidad", () => {
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const estado = (nombre, plantilla) => (p) => melisa.informe(nombre, { company: p.empresa, report_template: plantilla });
	return {
		pestanas: [
			{
				texto: "Asientos",
				vista: "asientos",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "total_debit", texto: "Monto", tipo: "dinero" },
					{ campo: "voucher_type", texto: "Tipo", traducir: true },
					{ campo: "user_remark", texto: "Concepto" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Journal Entry", (p) => ({ company: p.empresa })),
			},
			{
				texto: "Estados financieros",
				tarjetas: [
					["Situación financiera", "Activos, pasivos y patrimonio (NIIF PYMES)", estado("Balance Sheet", "NIIF PYMES - Situación Financiera")],
					["Resultado integral", "Ingresos, gastos y ganancia (NIIF PYMES)", estado("Profit and Loss Statement", "NIIF PYMES - Resultado Integral")],
					["Cambios en el patrimonio", "Movimiento del capital y resultados", reporte("Estado de Cambios en el Patrimonio")],
					["Juego completo con notas", "Los cuatro estados y sus notas, para imprimir", () => frappe.set_route("List", "Notas Estados Financieros")],
					["Flujos de efectivo", "Entradas y salidas de efectivo (NIIF PYMES)", estado("Cash Flow", "NIIF PYMES - Flujos de Efectivo")],
				],
			},
			{
				texto: "Ajustes NIIF",
				tarjetas: [
					["Cuentas incobrables", "Estimación según antigüedad de la cartera", (p) => melisa.ajuste("incobrables", p.empresa)],
					["Inventario", "Valor neto realizable de las existencias", (p) => melisa.ajuste("inventario", p.empresa)],
					["Deterioro de activos", "Ajustar el valor de un activo fijo", () => frappe.new_doc("Asset Value Adjustment")],
					["Provisiones", "Obligaciones de importe o fecha inciertos", (p) => melisa.ajuste("provision", p.empresa)],
					["Impuesto diferido", "Diferencias entre libros y base fiscal", (p) => melisa.ajuste("diferido", p.empresa)],
					["Arrendamientos", "Valor presente y tabla de amortización", (p) => melisa.ajuste("arrendamiento", p.empresa)],
				],
			},
			{
				texto: "Impuestos",
				tarjetas: [
					["Declaración mensual", "IVA, retenciones, anticipo de IR y municipal", reporte("Declaracion Mensual Nicaragua")],
					["Libro de ventas y compras", "RUC, base e IVA por documento", reporte("Libro Fiscal Nicaragua")],
					["Retenciones", "Categorías de retención en la fuente", () => frappe.set_route("List", "Tax Withholding Category")],
				],
			},
			{
				texto: "Planilla",
				tarjetas: [
					["Configurar planilla", "INSS, INATEC, IR y prestaciones", (p) => melisa.planilla(p.empresa)],
					["Empleados", "Ficha de cada trabajador", () => frappe.set_route("List", "Employee")],
					["Asignar salario", "Sueldo base de cada empleado", () => frappe.set_route("List", "Salary Structure Assignment")],
					["Generar planilla", "Colillas del mes y su asiento", () => frappe.set_route("List", "Payroll Entry")],
					["Colillas de pago", "Detalle por empleado", () => frappe.set_route("List", "Salary Slip")],
				],
			},
			{
				texto: "Libros y catálogo",
				tarjetas: [
					["Catálogo de cuentas", "Árbol del plan contable", () => frappe.set_route("Tree", "Account")],
					["Balanza de comprobación", "Sumas y saldos por cuenta", reporte("Trial Balance")],
					["Libro mayor", "Movimientos contables", reporte("General Ledger")],
					["Cierre de período", "Trasladar resultados al patrimonio", () => frappe.set_route("List", "Period Closing Voucher")],
				],
			},
		],
	};
});
