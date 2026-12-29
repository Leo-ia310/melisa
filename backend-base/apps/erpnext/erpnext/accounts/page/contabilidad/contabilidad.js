{% include "erpnext/public/js/melisa/modulo.js" %}
{% include "erpnext/public/js/melisa/ajustes.js" %}

melisa.pagina("contabilidad", "Contabilidad", () => {
	const hoy = () => frappe.datetime.get_today();
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const estado = (nombre, plantilla) => (p) => melisa.informe(nombre, { company: p.empresa, report_template: plantilla });
	const ajuste = (tipo) => (p) => melisa.ajuste(tipo, p.empresa);
	const lista = (doctype) => () => frappe.set_route("List", doctype);
	return {
		pestanas: [
			{
				texto: "Plan de cuentas",
				vista: "cuentas",
				filtro: "activo",
				columnas: [
					{ campo: "account_number", texto: "Número" },
					{ campo: "account_name", texto: "Descripción", traducir: true },
					{ campo: "root_type", texto: "Clasificación", traducir: true },
					{ campo: "account_type", texto: "Tipo", traducir: true },
					{ campo: "balance", texto: "Balance", tipo: "dinero" },
				],
				acciones: [
					melisa.crear("Account", (p) => ({ company: p.empresa }), "Crear cuenta"),
					melisa.abrir("Account"),
					{ texto: "Árbol", figura: "list-tree", libre: true, hacer: () => frappe.set_route("Tree", "Account") },
					{
						texto: "Movimientos",
						figura: "file-search",
						hacer: (d, p) =>
							melisa.informe("General Ledger", { company: p.empresa, account: [d.name], from_date: hoy().slice(0, 4) + "-01-01", to_date: hoy() }),
					},
					{ texto: "Importar", figura: "upload", libre: true, hacer: () => frappe.set_route("Form", "Chart of Accounts Importer") },
				],
			},
			{
				texto: "Diario general",
				vista: "asientos",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Nro. asiento" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "voucher_type", texto: "Fuente", traducir: true },
					{ campo: "user_remark", texto: "Referencia" },
					{ campo: "total_debit", texto: "Monto", tipo: "dinero" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Journal Entry", (p) => ({ company: p.empresa })),
			},
			{
				texto: "Libros",
				tarjetas: [
					["Libro mayor", "", reporte("General Ledger"), "book-open"],
					["Balanza de comprobación", "", reporte("Trial Balance"), "scale"],
					["Libro de ventas y compras", "", reporte("Libro Fiscal Nicaragua"), "book"],
					["Declaración mensual", "IVA, retenciones y anticipos", reporte("Declaracion Mensual Nicaragua"), "landmark"],
				],
			},
			{
				texto: "Estados financieros",
				tarjetas: [
					["Situación financiera", "", estado("Balance Sheet", "NIIF PYMES - Situación Financiera")],
					["Resultado integral", "", estado("Profit and Loss Statement", "NIIF PYMES - Resultado Integral")],
					["Cambios en el patrimonio", "", reporte("Estado de Cambios en el Patrimonio")],
					["Flujos de efectivo", "", estado("Cash Flow", "NIIF PYMES - Flujos de Efectivo")],
					["Juego completo con notas", "Para imprimir", lista("Notas Estados Financieros"), "printer"],
				],
			},
			{
				texto: "Cierre del período",
				tarjetas: [
					["Cuentas incobrables", "", ajuste("incobrables")],
					["Inventario", "Valor neto realizable", ajuste("inventario")],
					["Depreciación y deterioro", "Activos fijos", lista("Asset"), "building"],
					["Provisiones", "", ajuste("provision")],
					["Impuesto diferido", "", ajuste("diferido")],
					["Arrendamientos", "", ajuste("arrendamiento")],
					["Cerrar el período", "Trasladar el resultado", lista("Period Closing Voucher"), "lock"],
				],
			},
			{
				texto: "Cuentas de enlace",
				tarjetas: [
					["Cuentas de enlace", "Cuentas que usa cada operación", (p) => frappe.set_route("Form", "Company", p.empresa), "link"],
					["Centros de costo", "", () => frappe.set_route("Tree", "Cost Center"), "git-branch"],
				],
			},
		],
	};
});
