{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("cobrar", "Cuentas por cobrar", () => {
	const hoy = () => frappe.datetime.get_today();
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const estado = {
		texto: "Estado de cta.",
		figura: "file-search",
		hacer: (d, p) =>
			melisa.informe("General Ledger", {
				company: p.empresa,
				party_type: "Customer",
				party: [d.name],
				from_date: hoy().slice(0, 4) + "-01-01",
				to_date: hoy(),
			}),
	};
	const cartera = {
		texto: "Cartera",
		figura: "folder-open",
		hacer: (d, p) =>
			melisa.informe("Accounts Receivable", { company: p.empresa, party_type: "Customer", party: [d.name], report_date: hoy() }),
	};
	return {
		pestanas: [
			{
				texto: "Balance clientes",
				vista: "clientes",
				filtro: "activo",
				lateral: "Customer",
				columnas: [
					{ campo: "name", texto: "Código" },
					{ campo: "customer_name", texto: "Cliente" },
					{ campo: "last_date", texto: "Últ. mov.", tipo: "fecha" },
					{ campo: "balance", texto: "Saldo", tipo: "dinero" },
					{ campo: "share", texto: "%", tipo: "numero" },
				],
				acciones: [melisa.pago("Asignar pago", "Receive", "Customer"), cartera, estado],
			},
			{
				texto: "Saldos por períodos",
				tercero: "Customer",
				columnas: [
					{ campo: "name", texto: "Cliente" },
					{ campo: "range0", texto: "No vencido", tipo: "dinero" },
					{ campo: "range1", texto: "1 a 30", tipo: "dinero" },
					{ campo: "range2", texto: "31 a 60", tipo: "dinero" },
					{ campo: "range3", texto: "61 a 90", tipo: "dinero" },
					{ campo: "range4", texto: "Más de 90", tipo: "dinero" },
					{ campo: "total", texto: "Total", tipo: "dinero" },
				],
				acciones: [melisa.pago("Asignar pago", "Receive", "Customer"), cartera, estado],
			},
			{
				texto: "Documentos de pago",
				vista: "cobros",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "party_name", texto: "Cliente" },
					{ campo: "mode_of_payment", texto: "Forma de pago", traducir: true },
					{ campo: "reference_no", texto: "Referencia" },
					{ campo: "paid_amount", texto: "Monto", tipo: "dinero", moneda: "paid_from_account_currency" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Payment Entry", (p) => ({ company: p.empresa, payment_type: "Receive", party_type: "Customer" })),
			},
			{
				texto: "Reportes",
				tarjetas: [
					["Cuentas por cobrar", "", reporte("Accounts Receivable")],
					["Balance de clientes", "", reporte("Accounts Receivable Summary")],
					["Facturas por vendedor", "", reporte("Sales Person-wise Transaction Summary")],
					["Libro de ventas", "", reporte("Sales Register")],
					["Mayor de clientes", "", reporte("General Ledger")],
				],
			},
		],
	};
});
