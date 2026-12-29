{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("inventario", "Inventario", () => {
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	const kardex = {
		texto: "Kardex",
		figura: "list-ordered",
		hacer: (d, p) =>
			melisa.informe("Stock Ledger", {
				company: p.empresa,
				item_code: [d.name],
				from_date: frappe.datetime.add_months(frappe.datetime.get_today(), -12),
				to_date: frappe.datetime.get_today(),
			}),
	};
	const compras = [
		{ campo: "name", texto: "Número" },
		{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
		{ campo: "supplier_name", texto: "Proveedor" },
		{ campo: "bill_no", texto: "Fact. proveedor" },
		{ campo: "due_date", texto: "Vencimiento", tipo: "fecha" },
		{ campo: "currency", texto: "Moneda" },
		{ campo: "grand_total", texto: "Monto", tipo: "dinero", moneda: "currency" },
		{ texto: "Estado", tipo: "estado" },
	];
	const acciones_compra = () => [
		melisa.crear("Purchase Invoice", (p) => ({ company: p.empresa, update_stock: 1 })),
		melisa.abrir("Purchase Invoice"),
		melisa.imprimir("Purchase Invoice"),
		melisa.anular("Purchase Invoice"),
		melisa.contabilizar("Purchase Invoice"),
		melisa.pagar("Purchase Invoice", "Pagar doc."),
		melisa.devolver("Purchase Invoice", "purchase_invoice"),
		melisa.duplicar("Purchase Invoice"),
	];
	const productos = {
		texto: "Inventario",
		vista: "productos",
		filtro: "producto",
		columnas: [
			{ campo: "name", texto: "Código" },
			{ campo: "item_name", texto: "Descripción" },
			{ campo: "price", texto: "Precio", tipo: "dinero" },
			{ campo: "qty", texto: "Unidades", tipo: "numero" },
			{ campo: "stock_uom", texto: "Medida", traducir: true },
			{ campo: "item_group", texto: "Categoría", traducir: true },
			{ texto: "Estado", tipo: "estado" },
		],
		acciones: [
			melisa.crear("Item", null, "Crear producto"),
			melisa.abrir("Item"),
			{
				texto: "Modif. precios",
				figura: "tags",
				hacer: (d) => {
					frappe.route_options = { item_code: d.name };
					frappe.set_route("List", "Item Price");
				},
			},
			melisa.retirar("Item"),
			{
				texto: "Transferir",
				figura: "arrow-left-right",
				libre: true,
				cuando: () => frappe.model.can_create("Stock Entry"),
				hacer: (_, p) => frappe.new_doc("Stock Entry", { company: p.empresa, stock_entry_type: "Material Transfer" }),
			},
			kardex,
			melisa.duplicar("Item"),
		],
	};
	return {
		inicial: 0,
		pestanas: [
			productos,
			{ texto: "Compras", vista: "compras", fechas: true, filtro: "factura", columnas: compras, acciones: acciones_compra() },
			{
				texto: "Cotizaciones",
				vista: "cotizaciones_compra",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "transaction_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "supplier_name", texto: "Proveedor" },
					{ campo: "grand_total", texto: "Monto", tipo: "dinero", moneda: "currency" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Supplier Quotation", (p) => ({ company: p.empresa })),
			},
			{ texto: "Devoluciones", vista: "devoluciones_compra", fechas: true, filtro: "factura", columnas: compras, acciones: acciones_compra() },
			{
				texto: "Kardex",
				tarjetas: [
					["Kardex", "Movimientos de cada producto", reporte("Stock Ledger"), "list-ordered"],
					["Existencias", "Cantidad y valor por bodega", reporte("Stock Balance"), "boxes"],
				],
			},
			{
				texto: "Otros",
				vista: "movimientos_inventario",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "stock_entry_type", texto: "Entrada / salida", traducir: true },
					{ campo: "total_incoming_value", texto: "Entrada", tipo: "dinero" },
					{ campo: "total_outgoing_value", texto: "Salida", tipo: "dinero" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Stock Entry", (p) => ({ company: p.empresa })),
			},
			{
				texto: "Reportes",
				tarjetas: [
					["Lista de precios", "", () => frappe.set_route("List", "Item Price"), "tags"],
					["Existencias", "", reporte("Stock Balance"), "boxes"],
					["Libro de compras", "", reporte("Purchase Register")],
					["Compras por producto", "", reporte("Item-wise Purchase Register")],
				],
			},
		],
	};
});
