{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("clientes", "Clientes y proveedores", () => {
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const pestana = (texto, vista, doctype, campo, tipo) => ({
		texto,
		vista,
		filtro: "activo",
		columnas: [
			{ campo: "name", texto: "Código" },
			{ campo, texto: "Nombre" },
			{ campo: "tax_id", texto: "RUC / Cédula" },
			{ campo: "mobile_no", texto: "Teléfono" },
			{ campo: "email_id", texto: "Correo electrónico" },
			{ texto: "Estado", tipo: "estado" },
		],
		acciones: [
			melisa.crear(doctype),
			melisa.abrir(doctype),
			melisa.retirar(doctype),
			{
				texto: "Balance",
				figura: "circle-dollar-sign",
				hacer: (d, p) =>
					melisa.informe("General Ledger", {
						company: p.empresa,
						party_type: tipo,
						party: [d.name],
						from_date: frappe.datetime.get_today().slice(0, 4) + "-01-01",
						to_date: frappe.datetime.get_today(),
					}),
			},
		],
	});
	return {
		pestanas: [
			pestana("Clientes", "clientes", "Customer", "customer_name", "Customer"),
			pestana("Proveedores", "proveedores", "Supplier", "supplier_name", "Supplier"),
			{
				texto: "Reportes",
				tarjetas: [
					["Lista de clientes", "", () => frappe.set_route("List", "Customer", "Report"), "users"],
					["Lista de proveedores", "", () => frappe.set_route("List", "Supplier", "Report"), "truck"],
					["Clientes por vendedor", "", reporte("Sales Person-wise Transaction Summary")],
				],
			},
		],
	};
});
