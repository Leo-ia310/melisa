{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("pagar", "Cuentas por pagar", () => {
	const hoy = () => frappe.datetime.get_today();
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const estado = {
		texto: "Estado de cta.",
		figura: "file-search",
		hacer: (d, p) =>
			melisa.informe("General Ledger", {
				company: p.empresa,
				party_type: "Supplier",
				party: [d.name],
				from_date: hoy().slice(0, 4) + "-01-01",
				to_date: hoy(),
			}),
	};
	const cartera = {
		texto: "Cartera",
		figura: "folder-open",
		hacer: (d, p) =>
			melisa.informe("Accounts Payable", { company: p.empresa, party_type: "Supplier", party: [d.name], report_date: hoy() }),
	};
	return {
		pestanas: [
			{
				texto: "Balance proveedores",
				vista: "proveedores",
				filtro: "activo",
				lateral: "Supplier",
				columnas: [
					{ campo: "name", texto: "Código" },
					{ campo: "supplier_name", texto: "Proveedor" },
					{ campo: "last_date", texto: "Últ. mov.", tipo: "fecha" },
					{ campo: "balance", texto: "Saldo", tipo: "dinero" },
					{ campo: "share", texto: "%", tipo: "numero" },
				],
				acciones: [melisa.pago("Pagar", "Pay", "Supplier"), cartera, estado],
			},
			{
				texto: "Saldos por períodos",
				tercero: "Supplier",
				columnas: [
					{ campo: "name", texto: "Proveedor" },
					{ campo: "range0", texto: "No vencido", tipo: "dinero" },
					{ campo: "range1", texto: "1 a 30", tipo: "dinero" },
					{ campo: "range2", texto: "31 a 60", tipo: "dinero" },
					{ campo: "range3", texto: "61 a 90", tipo: "dinero" },
					{ campo: "range4", texto: "Más de 90", tipo: "dinero" },
					{ campo: "total", texto: "Total", tipo: "dinero" },
				],
				acciones: [melisa.pago("Pagar", "Pay", "Supplier"), cartera, estado],
			},
			{
				texto: "Documentos de pago",
				vista: "pagos",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "party_name", texto: "Proveedor" },
					{ campo: "mode_of_payment", texto: "Forma de pago", traducir: true },
					{ campo: "reference_no", texto: "Referencia" },
					{ campo: "paid_amount", texto: "Monto", tipo: "dinero", moneda: "paid_from_account_currency" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Payment Entry", (p) => ({ company: p.empresa, payment_type: "Pay", party_type: "Supplier" })),
			},
			{
				texto: "Reportes",
				tarjetas: [
					["Cuentas por pagar", "", reporte("Accounts Payable")],
					["Balance de proveedores", "", reporte("Accounts Payable Summary")],
					["Libro de compras", "", reporte("Purchase Register")],
					["Mayor de proveedores", "", reporte("General Ledger")],
				],
			},
		],
	};
});
