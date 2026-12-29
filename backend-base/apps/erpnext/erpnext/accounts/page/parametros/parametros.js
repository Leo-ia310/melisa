{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("parametros", "Parámetros del sistema", () => {
	const lista = (doctype) => () => frappe.set_route("List", doctype);
	return {
		pestanas: [
			{
				texto: "Generales",
				tarjetas: [
					["Nombre de la empresa", "RUC, dirección y teléfono", (p) => frappe.set_route("Form", "Company", p.empresa), "building"],
					["Moneda, país y fecha", "", () => frappe.set_route("Form", "System Settings"), "globe"],
					["Logo de la empresa", "", lista("Letter Head"), "image"],
					["Formatos de documentos", "Factura y recibo", lista("Print Format"), "printer"],
				],
			},
			{
				texto: "Tablas",
				tarjetas: [
					["Impuestos de venta", "", lista("Sales Taxes and Charges Template"), "percent"],
					["Impuestos de compra", "", lista("Purchase Taxes and Charges Template"), "percent"],
					["Retenciones", "", lista("Tax Withholding Category"), "percent"],
					["Términos de pago", "", lista("Payment Terms Template"), "calendar"],
					["Vendedores", "", lista("Sales Person"), "users"],
					["Categorías de productos", "", () => frappe.set_route("Tree", "Item Group"), "list-tree"],
					["Bodegas", "", () => frappe.set_route("Tree", "Warehouse"), "boxes"],
					["Unidades de medida", "", lista("UOM"), "ruler"],
					["Tasas de cambio", "", lista("Currency Exchange"), "arrow-left-right"],
					["Años fiscales", "", lista("Fiscal Year"), "calendar"],
				],
			},
			{
				texto: "Acceso y respaldo",
				tarjetas: [
					["Usuarios", "Claves y permisos", lista("User"), "key"],
					["Respaldar", "Copias de seguridad", () => frappe.set_route("backups"), "hard-drive"],
				],
			},
		],
	};
});
