{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("inventario", "Inventario", () => {
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	return {
		pestanas: [
			{
				texto: "Productos",
				vista: "productos",
				filtro: "producto",
				columnas: [
					{ campo: "name", texto: "Código" },
					{ campo: "item_name", texto: "Descripción" },
					{ campo: "qty", texto: "Existencia", tipo: "numero" },
					{ campo: "price", texto: "Precio venta", tipo: "dinero" },
					{ campo: "stock_uom", texto: "Unidad", traducir: true },
					{ campo: "item_group", texto: "Grupo", traducir: true },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: [
					melisa.crear("Item"),
					melisa.abrir("Item"),
					melisa.duplicar("Item"),
					{
						texto: "Kardex",
						hacer: (d, p) =>
							melisa.informe("Stock Ledger", {
								company: p.empresa,
								item_code: [d.name],
								from_date: frappe.datetime.add_months(frappe.datetime.get_today(), -12),
								to_date: frappe.datetime.get_today(),
							}),
					},
					{
						texto: "Precios",
						hacer: (d) => {
							frappe.route_options = { item_code: d.name };
							frappe.set_route("List", "Item Price");
						},
					},
				],
			},
			{
				texto: "Entradas y salidas",
				vista: "movimientos_inventario",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "stock_entry_type", texto: "Tipo", traducir: true },
					{ campo: "total_incoming_value", texto: "Entrada", tipo: "dinero" },
					{ campo: "total_outgoing_value", texto: "Salida", tipo: "dinero" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Stock Entry", (p) => ({ company: p.empresa })),
			},
			{
				texto: "Reportes",
				tarjetas: [
					["Existencias", "Cantidad y valor por bodega", reporte("Stock Balance")],
					["Kardex", "Movimientos de cada producto", reporte("Stock Ledger")],
					["Existencia proyectada", "Pedidos y reservas pendientes", reporte("Stock Projected Qty")],
				],
			},
		],
	};
});
