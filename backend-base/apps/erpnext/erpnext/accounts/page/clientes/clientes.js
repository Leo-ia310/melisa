{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("clientes", "Clientes", () => {
	const hoy = () => frappe.datetime.get_today();
	const inicio_anio = () => hoy().slice(0, 4) + "-01-01";
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const terceros = {
		texto: "Clientes",
		vista: "clientes",
		filtro: "activo",
		columnas: [
			{ campo: "customer_name", texto: "Nombre" },
			{ campo: "tax_id", texto: "RUC / Cédula" },
			{ campo: "balance", texto: "Saldo", tipo: "dinero" },
			{ campo: "mobile_no", texto: "Teléfono" },
			{ campo: "email_id", texto: "Correo" },
			{ campo: "customer_group", texto: "Grupo", traducir: true },
			{ texto: "Estado", tipo: "estado" },
		],
		acciones: [
			melisa.crear("Customer"),
			melisa.abrir("Customer"),
			{
				texto: "Estado de cuenta",
				hacer: (d, p) =>
					melisa.informe("General Ledger", {
						company: p.empresa,
						party_type: "Customer",
						party: [d.name],
						from_date: inicio_anio(),
						to_date: hoy(),
					}),
			},
			{
				texto: "Facturar",
				cuando: () => frappe.model.can_create("Sales Invoice"),
				hacer: (d, p) => frappe.new_doc("Sales Invoice", { company: p.empresa, customer: d.name }),
			},
			{
				texto: "Cobrar",
				cuando: () => frappe.model.can_create("Payment Entry"),
				hacer: (d, p) =>
					// el formulario borra el tercero al fijar su tipo: se asigna después
					frappe
						.new_doc("Payment Entry", { company: p.empresa, payment_type: "Receive" })
						.then(() => frappe.after_ajax())
						.then(() => cur_frm.set_value("party_type", "Customer"))
						.then(() => cur_frm.set_value("party", d.name)),
			},
		],
	};

	const pagos = {
		texto: "Cobros",
		vista: "cobros",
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
			payment_type: "Receive",
			party_type: "Customer",
		})),
	};
	return {
		pestanas: [
			terceros,
			pagos,
			{
				texto: "Reportes",
				tarjetas: [
					["Cuentas por cobrar", "Saldos pendientes por antigüedad", reporte("Accounts Receivable")],
					["Saldos por cliente", "Un renglón por cliente", reporte("Accounts Receivable Summary")],
				],
			},
		],
	};
});
