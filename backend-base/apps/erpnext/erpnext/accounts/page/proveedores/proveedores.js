{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("proveedores", "Proveedores", () => {
	const hoy = () => frappe.datetime.get_today();
	const inicio_anio = () => hoy().slice(0, 4) + "-01-01";
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const terceros = {
		texto: "Proveedores",
		vista: "proveedores",
		filtro: "activo",
		columnas: [
			{ campo: "supplier_name", texto: "Nombre" },
			{ campo: "tax_id", texto: "RUC / Cédula" },
			{ campo: "balance", texto: "Saldo", tipo: "dinero" },
			{ campo: "mobile_no", texto: "Teléfono" },
			{ campo: "email_id", texto: "Correo" },
			{ campo: "supplier_group", texto: "Grupo", traducir: true },
			{ texto: "Estado", tipo: "estado" },
		],
		acciones: [
			melisa.crear("Supplier"),
			melisa.abrir("Supplier"),
			{
				texto: "Estado de cuenta",
				hacer: (d, p) =>
					melisa.informe("General Ledger", {
						company: p.empresa,
						party_type: "Supplier",
						party: [d.name],
						from_date: inicio_anio(),
						to_date: hoy(),
					}),
			},
			{
				texto: "Registrar compra",
				cuando: () => frappe.model.can_create("Purchase Invoice"),
				hacer: (d, p) => frappe.new_doc("Purchase Invoice", { company: p.empresa, supplier: d.name }),
			},
			{
				texto: "Pagar",
				cuando: () => frappe.model.can_create("Payment Entry"),
				hacer: (d, p) =>
					// el formulario borra el tercero al fijar su tipo: se asigna después
					frappe
						.new_doc("Payment Entry", { company: p.empresa, payment_type: "Pay" })
						.then(() => frappe.after_ajax())
						.then(() => cur_frm.set_value("party_type", "Supplier"))
						.then(() => cur_frm.set_value("party", d.name)),
			},
		],
	};

	const columnas = [
		{ campo: "name", texto: "Número" },
		{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
		{ campo: "supplier_name", texto: "Proveedor" },
		{ campo: "grand_total", texto: "Monto", tipo: "dinero", moneda: "currency" },
		{ texto: "Estado", tipo: "estado" },
		{ campo: "due_date", texto: "Vence", tipo: "fecha" },
		{ campo: "bill_no", texto: "Factura proveedor" },
		{ campo: "currency", texto: "Moneda" },
	];
	const acciones = () => [
		melisa.crear("Purchase Invoice", (p) => ({ company: p.empresa })),
		melisa.abrir("Purchase Invoice"),
		melisa.contabilizar("Purchase Invoice"),
		melisa.imprimir("Purchase Invoice"),
		melisa.anular("Purchase Invoice"),
		melisa.pagar("Purchase Invoice", "Pagar"),
		melisa.devolver("Purchase Invoice", "purchase_invoice"),
		melisa.duplicar("Purchase Invoice"),
	];

	const pagos = {
		texto: "Pagos",
		vista: "pagos",
		fechas: true,
		filtro: "documento",
		columnas: [
			{ campo: "name", texto: "Número" },
			{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
			{ campo: "party_name", texto: "Tercero" },
			{ campo: "paid_amount", texto: "Monto", tipo: "dinero", moneda: "paid_from_account_currency" },
			{ campo: "mode_of_payment", texto: "Forma de pago", traducir: true },
			{ campo: "reference_no", texto: "Referencia" },
			{ texto: "Estado", tipo: "estado" },
		],
		acciones: melisa.acciones_documento("Payment Entry", (p) => ({
			company: p.empresa,
			payment_type: "Pay",
			party_type: "Supplier",
		})),
	};
	return {
		pestanas: [
			terceros,
			{ texto: "Compras", vista: "compras", fechas: true, filtro: "factura", columnas, acciones: acciones() },
			{ texto: "Devoluciones", vista: "devoluciones_compra", fechas: true, filtro: "factura", columnas, acciones: acciones() },
			pagos,
			{
				texto: "Reportes",
				tarjetas: [
					["Cuentas por pagar", "Saldos pendientes por antigüedad", reporte("Accounts Payable")],
					["Saldos por proveedor", "Un renglón por proveedor", reporte("Accounts Payable Summary")],
					["Libro de compras", "Facturas de compra con sus impuestos", reporte("Purchase Register")],
				],
			},
		],
	};
});
