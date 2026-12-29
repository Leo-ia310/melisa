{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("bancos", "Caja y bancos", () => {
	const hoy = () => frappe.datetime.get_today();
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const movimiento = (texto, tipo, primario) => ({
		texto,
		primario,
		libre: true,
		cuando: () => frappe.model.can_create("Payment Entry"),
		hacer: (_, p) => frappe.new_doc("Payment Entry", { company: p.empresa, payment_type: tipo }),
	});
	return {
		pestanas: [
			{
				texto: "Cuentas",
				vista: "cuentas_dinero",
				filtro: "activo",
				columnas: [
					{ campo: "account_number", texto: "Código" },
					{ campo: "account_name", texto: "Cuenta" },
					{ campo: "balance", texto: "Saldo", tipo: "dinero" },
					{ campo: "account_type", texto: "Tipo", traducir: true },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: [
					movimiento("Transferir", "Internal Transfer", true),
					{
						texto: "Movimientos",
						abrir: true,
						hacer: (d, p) =>
							melisa.informe("General Ledger", {
								company: p.empresa,
								account: [d.name],
								from_date: hoy().slice(0, 4) + "-01-01",
								to_date: hoy(),
							}),
					},
					{ texto: "Ficha de la cuenta", hacer: (d) => frappe.set_route("Form", "Account", d.name) },
				],
			},
			{
				texto: "Depósitos y retiros",
				vista: "movimientos_dinero",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "payment_type", texto: "Tipo", traducir: true },
					{ campo: "party_name", texto: "Tercero" },
					{ campo: "paid_amount", texto: "Monto", tipo: "dinero", moneda: "paid_from_account_currency" },
					{ campo: "reference_no", texto: "Cheque / Ref." },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Payment Entry", (p) => ({ company: p.empresa })),
			},
			{
				texto: "Conciliación y reportes",
				tarjetas: [
					["Conciliación bancaria", "Comparar con el estado del banco", () => frappe.set_route("Form", "Bank Reconciliation Tool")],
					["Cuentas bancarias", "Registrar bancos y números de cuenta", () => frappe.set_route("List", "Bank Account")],
					["Libro mayor", "Movimientos de todas las cuentas", reporte("General Ledger")],
				],
			},
		],
	};
});
