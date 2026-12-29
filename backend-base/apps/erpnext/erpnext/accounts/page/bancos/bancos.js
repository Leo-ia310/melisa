{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("bancos", "Cuentas corrientes", () => {
	const hoy = () => frappe.datetime.get_today();
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const movimiento = (texto, figura, tipo) => ({
		texto,
		figura,
		libre: true,
		cuando: () => frappe.model.can_create("Payment Entry"),
		hacer: (_, p) => frappe.new_doc("Payment Entry", { company: p.empresa, payment_type: tipo }),
	});
	const columnas = [
		{ campo: "name", texto: "Número" },
		{ campo: "posting_date", texto: "Emitido", tipo: "fecha" },
		{ campo: "party_name", texto: "Pagado a" },
		{ campo: "reference_no", texto: "Cheque / Ref." },
		{ campo: "paid_amount", texto: "Monto", tipo: "dinero", moneda: "paid_from_account_currency" },
		{ texto: "Situación", tipo: "estado" },
	];
	const documento = () => melisa.acciones_documento("Payment Entry", (p) => ({ company: p.empresa, payment_type: "Pay" }));
	return {
		pestanas: [
			{ texto: "Chequera", vista: "pagos", fechas: true, filtro: "documento", columnas, acciones: documento() },
			{
				texto: "Depósitos y retiros",
				vista: "movimientos_dinero",
				fechas: true,
				filtro: "documento",
				columnas: [...columnas.slice(0, 2), { campo: "payment_type", texto: "Tipo", traducir: true }, ...columnas.slice(2)],
				acciones: [
					movimiento("Depósito", "arrow-down-to-line", "Receive"),
					movimiento("Retiro", "arrow-up-from-line", "Pay"),
					movimiento("Transferir", "arrow-left-right", "Internal Transfer"),
					melisa.abrir("Payment Entry"),
					melisa.imprimir("Payment Entry"),
					melisa.anular("Payment Entry"),
				],
			},
			{
				texto: "Consultas",
				vista: "cuentas_dinero",
				filtro: "activo",
				columnas: [
					{ campo: "account_number", texto: "Código" },
					{ campo: "account_name", texto: "Cuenta", traducir: true },
					{ campo: "account_type", texto: "Tipo", traducir: true },
					{ campo: "balance", texto: "Saldo", tipo: "dinero" },
				],
				acciones: [
					{
						texto: "Movimientos",
						figura: "file-search",
						abrir: true,
						hacer: (d, p) =>
							melisa.informe("General Ledger", {
								company: p.empresa,
								account: [d.name],
								from_date: hoy().slice(0, 4) + "-01-01",
								to_date: hoy(),
							}),
					},
				],
			},
			{
				texto: "Cheques cobrados",
				tarjetas: [
					["Marcar cheques cobrados", "Fecha en que el banco los pagó", () => frappe.set_route("Form", "Bank Clearance"), "check-check"],
					["Reconciliación", "Comparar con el estado del banco", () => frappe.set_route("Form", "Bank Reconciliation Tool"), "scale"],
				],
			},
			{
				texto: "Varios",
				tarjetas: [
					["Cuentas bancarias", "Abrir o modificar cuentas", () => frappe.set_route("List", "Bank Account"), "landmark"],
					["Bancos", "", () => frappe.set_route("List", "Bank"), "building"],
					["Formas de pago", "", () => frappe.set_route("List", "Mode of Payment"), "wallet"],
					["Libro de bancos", "", reporte("General Ledger")],
				],
			},
		],
	};
});
