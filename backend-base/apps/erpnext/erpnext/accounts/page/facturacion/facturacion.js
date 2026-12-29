{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("facturacion", "Facturación", () => {
	const columnas = [
		{ campo: "name", texto: "Número" },
		{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
		{ campo: "customer_name", texto: "Ofrecido a" },
		{ campo: "payment_terms_template", texto: "Términos" },
		{ campo: "po_no", texto: "Ref. cliente" },
		{ campo: "due_date", texto: "Vencimiento", tipo: "fecha" },
		{ campo: "currency", texto: "Moneda" },
		{ campo: "seller", texto: "Vendedor" },
		{ campo: "grand_total", texto: "Monto", tipo: "dinero", moneda: "currency" },
		{ texto: "Estado", tipo: "estado" },
	];
	const acciones = () => [
		melisa.crear("Sales Invoice", (p) => ({ company: p.empresa })),
		melisa.abrir("Sales Invoice"),
		melisa.imprimir("Sales Invoice"),
		melisa.anular("Sales Invoice"),
		melisa.contabilizar("Sales Invoice"),
		melisa.correo("Sales Invoice", "Factura"),
		melisa.pagar("Sales Invoice", "Pagar doc."),
		melisa.devolver("Sales Invoice", "sales_invoice"),
		melisa.duplicar("Sales Invoice"),
	];
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	return {
		pestanas: [
			{ texto: "Facturas", vista: "facturas", fechas: true, filtro: "factura", columnas, acciones: acciones() },
			{ texto: "Devoluciones", vista: "devoluciones_venta", fechas: true, filtro: "factura", columnas, acciones: acciones() },
			{
				texto: "Estimados",
				vista: "cotizaciones_venta",
				fechas: true,
				filtro: "documento",
				columnas: [
					{ campo: "name", texto: "Número" },
					{ campo: "transaction_date", texto: "Fecha", tipo: "fecha" },
					{ campo: "customer_name", texto: "Ofrecido a" },
					{ campo: "currency", texto: "Moneda" },
					{ campo: "grand_total", texto: "Monto", tipo: "dinero", moneda: "currency" },
					{ texto: "Estado", tipo: "estado" },
				],
				acciones: melisa.acciones_documento("Quotation", (p) => ({ company: p.empresa })),
			},
			{
				texto: "Reportes",
				tarjetas: [
					["Libro de ventas", "", reporte("Sales Register")],
					["Ventas por producto", "", reporte("Item-wise Sales Register")],
					["Ventas por vendedor", "", reporte("Sales Person-wise Transaction Summary")],
					["Facturas por cobrar", "", reporte("Accounts Receivable")],
				],
			},
		],
	};
});
