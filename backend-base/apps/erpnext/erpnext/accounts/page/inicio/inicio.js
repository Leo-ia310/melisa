{% include "erpnext/public/js/melisa/modulo.js" %}

frappe.pages["inicio"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({ parent: wrapper, title: "MELISA", single_column: true });
	frappe.dom.set_style(melisa.ESTILO, "melisa-estilo");
	const $root = $(`<div class="melisa-screen"><div class="melisa-cards"></div></div>`).appendTo(page.main);
	const modulos = [
		["facturacion", "Facturación", "Facturas, devoluciones y estimados", "receipt-text"],
		["inventario", "Inventario", "Productos, compras y kardex", "package"],
		["cobrar", "Cuentas por cobrar", "Saldos y pagos de clientes", "hand-coins"],
		["pagar", "Cuentas por pagar", "Saldos y pagos a proveedores", "credit-card"],
		["bancos", "Cuentas corrientes", "Cheques, depósitos y reconciliación", "landmark"],
		["clientes", "Clientes y proveedores", "Fichas y balances", "users"],
		["point-of-sale", "Punto de venta", "Ventas de mostrador", "store"],
		["contabilidad", "Contabilidad", "Cuentas, asientos, libros y estados", "calculator"],
		["planilla", "Planilla", "INSS, IR y prestaciones", "id-card"],
		["parametros", "Parámetros", "Empresa, tablas y usuarios", "settings"],
	];
	melisa.tarjetas(
		$root.find(".melisa-cards"),
		modulos
			.filter(([id]) => !frappe.boot.page_info || frappe.boot.page_info[id])
			.map(([id, titulo, ayuda, figura]) => ({ titulo, ayuda, figura, abrir: () => frappe.set_route(id) }))
	);
};
