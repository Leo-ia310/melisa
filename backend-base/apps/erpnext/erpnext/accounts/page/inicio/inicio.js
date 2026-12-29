{% include "erpnext/public/js/melisa/modulo.js" %}

frappe.pages["inicio"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({ parent: wrapper, title: "MELISA", single_column: true });
	frappe.dom.set_style(melisa.ESTILO, "melisa-estilo");
	const $root = $(`<div class="melisa-screen"><div class="melisa-cards"></div></div>`).appendTo(page.main);
	const modulos = [
		["facturacion", "Facturación", "Facturas, devoluciones y cobros"],
		["inventario", "Inventario", "Productos, existencias y kardex"],
		["clientes", "Clientes", "Saldos, cobros y estados de cuenta"],
		["proveedores", "Proveedores", "Compras y cuentas por pagar"],
		["bancos", "Caja y bancos", "Depósitos, retiros y conciliación"],
		["contabilidad", "Contabilidad", "Asientos y estados financieros NIIF"],
	];
	const lista = modulos
		.filter(([id]) => melisa.permitido(id))
		.map(([id, titulo, ayuda]) => ({ titulo, ayuda, abrir: () => frappe.set_route(id) }));
	if (frappe.model.can_read("Company")) {
		lista.push({ titulo: "Configuración", ayuda: "Empresa, impuestos y parámetros", abrir: () => frappe.set_route("List", "Company") });
	}
	melisa.tarjetas($root.find(".melisa-cards"), lista);
};
