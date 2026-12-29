{% include "erpnext/public/js/melisa/modulo.js" %}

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
					["Flujos de efectivo", "Entradas y salidas de efectivo (NIIF PYMES)", estado("Cash Flow", "NIIF PYMES - Flujos de Efectivo")],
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
