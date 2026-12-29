{% include "erpnext/public/js/melisa/modulo.js" %}

melisa.pagina("facturacion", "Facturación", () => {
	const columnas = [
		{ campo: "name", texto: "Número" },
		{ campo: "posting_date", texto: "Fecha", tipo: "fecha" },
		{ campo: "customer_name", texto: "Cliente" },
		{ campo: "grand_total", texto: "Monto", tipo: "dinero", moneda: "currency" },
		{ texto: "Estado", tipo: "estado" },
		{ campo: "due_date", texto: "Vence", tipo: "fecha" },
		{ campo: "po_no", texto: "Ref. cliente" },
		{ campo: "payment_terms_template", texto: "Términos" },
		{ campo: "currency", texto: "Moneda" },
	];
	const acciones = () => [
		melisa.crear("Sales Invoice", (p) => ({ company: p.empresa })),
		melisa.abrir("Sales Invoice"),
		melisa.contabilizar("Sales Invoice"),
		melisa.imprimir("Sales Invoice"),
		melisa.anular("Sales Invoice"),
		melisa.pagar("Sales Invoice", "Cobrar"),
		melisa.devolver("Sales Invoice", "sales_invoice"),
		melisa.correo("Sales Invoice", "Factura"),
		melisa.duplicar("Sales Invoice"),
	];
	const reporte = (nombre) => (p) => melisa.informe(nombre, { company: p.empresa });
	return {
		pestanas: [
			{ texto: "Facturas", vista: "facturas", fechas: true, filtro: "factura", columnas, acciones: acciones() },
			{ texto: "Devoluciones", vista: "devoluciones_venta", fechas: true, filtro: "factura", columnas, acciones: acciones() },
			{
				texto: "Reportes",
				tarjetas: [
					["Libro de ventas", "Facturas del período con sus impuestos", reporte("Sales Register")],
					["Ventas por producto", "Cantidades y montos por artículo", reporte("Item-wise Sales Register")],
					["Cuentas por cobrar", "Saldos pendientes por antigüedad", reporte("Accounts Receivable")],
				],
			},
		],
	};
});
