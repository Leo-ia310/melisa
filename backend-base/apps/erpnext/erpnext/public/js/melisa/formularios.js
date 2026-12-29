// Interfaz de MELISA que se carga con el escritorio: vistas simples de los
// formularios y ocultación del menú lateral en las pantallas de módulo.
(() => {
	const PREFERENCIA = "melisa_factura_completa";
	// mismo orden de módulos que un sistema de escritorio clásico
	const MODULOS = [
		["inicio", "Inicio", "house"],
		["facturacion", "Facturación", "receipt-text"],
		["inventario", "Inventario", "package"],
		["cobrar", "Cuentas por cobrar", "hand-coins"],
		["pagar", "Cuentas por pagar", "credit-card"],
		["bancos", "Cuentas corrientes", "landmark"],
		["clientes", "Clientes y proveedores", "users"],
		["point-of-sale", "Punto de venta", "store"],
		["contabilidad", "Contabilidad", "calculator"],
		["planilla", "Planilla", "id-card"],
		["parametros", "Parámetros", "settings"],
	];
	const ESTILO = `
		.melisa-oculto { display: none !important; }
		.body-sidebar-container, .dock, .desk-dock, .body-dock { display: none !important; }
		#melisa-barra { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px; padding: 6px 8px; border-bottom: 1px solid var(--border-color); background: var(--subtle-fg); }
		#melisa-barra button { display: flex; flex-direction: column; align-items: center; gap: 3px; min-width: 88px; max-width: 110px; padding: 6px 4px; border: 1px solid transparent; border-radius: var(--border-radius-md); background: none; color: var(--text-color); font-size: var(--text-xs); font-weight: 600; line-height: 1.2; }
		#melisa-barra button:hover { background: var(--card-bg); border-color: var(--border-color); }
		#melisa-barra button.active { background: var(--card-bg); border-color: var(--primary); box-shadow: inset 0 -3px 0 var(--primary); }
		@media (max-width: 900px) {
			#melisa-barra { flex-wrap: nowrap; justify-content: flex-start; overflow-x: auto; }
			#melisa-barra button { flex: 0 0 auto; min-width: 76px; }
		}
		@media print { #melisa-barra { display: none; } }
	`;

	const VENTA_Y_COMPRA = [
		"company", "posting_date", "due_date", "return_against", "currency", "conversion_rate",
		"update_stock", "set_warehouse", "items", "total_qty", "net_total", "taxes_and_charges", "taxes",
		"taxes_and_charges_added", "taxes_and_charges_deducted", "total_taxes_and_charges",
		"additional_discount_percentage", "discount_amount", "grand_total", "rounded_total", "in_words",
		"outstanding_amount", "payment_terms_template",
	];

	const CAMPOS = {
		"Sales Invoice": [...VENTA_Y_COMPRA, "customer", "po_no"],
		"Purchase Invoice": [...VENTA_Y_COMPRA, "supplier", "bill_no", "bill_date"],
		"Payment Entry": [
			"payment_type", "posting_date", "company", "mode_of_payment", "party_type", "party", "party_name",
			"paid_from", "paid_to", "paid_amount", "received_amount", "source_exchange_rate",
			"target_exchange_rate", "references", "total_allocated_amount", "unallocated_amount",
			"difference_amount", "deductions", "reference_no", "reference_date", "remarks",
		],
		"Journal Entry": [
			"company", "voucher_type", "posting_date", "accounts", "cheque_no", "cheque_date", "total_debit",
			"total_credit", "difference", "multi_currency", "user_remark",
		],
		"Stock Entry": [
			"company", "stock_entry_type", "posting_date", "from_warehouse", "to_warehouse", "items",
			"total_incoming_value", "total_outgoing_value", "remarks",
		],
		Item: [
			"item_code", "item_name", "item_group", "stock_uom", "is_stock_item", "disabled", "standard_rate",
			"valuation_rate", "opening_stock", "brand", "description", "barcodes",
		],
		Customer: [
			"customer_name", "customer_type", "customer_group", "territory", "tax_id", "payment_terms",
			"mobile_no", "email_id", "disabled",
		],
		Supplier: [
			"supplier_name", "supplier_type", "supplier_group", "country", "tax_id", "payment_terms",
			"mobile_no", "email_id", "disabled",
		],
	};

	// nombres más naturales que los de la traducción original
	const ETIQUETAS = { company: "Empresa", tax_id: "RUC / Cédula", po_no: "Orden de compra del cliente" };

	const SIN_VALOR = ["Section Break", "Column Break", "Tab Break"];

	function aplicar(frm) {
		frappe.dom.set_style(ESTILO, "melisa-formularios");
		const campos = new Set(CAMPOS[frm.doctype]);
		const simple = localStorage.getItem(PREFERENCIA) !== "1";
		// un campo obligatorio y vacío nunca se oculta: no se podría guardar
		const visible = (field) =>
			campos.has(field.df.fieldname) || (field.df.reqd && !frm.doc[field.df.fieldname]);

		Object.entries(ETIQUETAS).forEach(([campo, etiqueta]) => {
			frm.fields_dict[campo] && frm.set_df_property(campo, "label", etiqueta);
		});
		Object.values(frm.fields_dict).forEach((field) => {
			if (SIN_VALOR.includes(field.df.fieldtype)) return;
			field.$wrapper && field.$wrapper.toggleClass("melisa-oculto", simple && !visible(field));
		});
		const secciones = frm.layout.sections || [];
		secciones.forEach((seccion) => {
			seccion.wrapper.toggleClass("melisa-oculto", simple && !seccion.fields_list.some(visible));
		});
		(frm.layout.tabs || []).forEach((tab, i) => {
			if (!i) return;
			const util = secciones.some(
				(s) => s.fields_list.some(visible) && $.contains(tab.wrapper[0], s.wrapper[0])
			);
			tab.tab_link.toggleClass("melisa-oculto", simple && !util);
			if (simple && !util && tab.is_active()) frm.layout.tabs[0].set_active();
		});

		frm.remove_custom_button("Ver todos los campos");
		frm.remove_custom_button("Vista simple");
		frm.add_custom_button(simple ? "Ver todos los campos" : "Vista simple", () => {
			localStorage.setItem(PREFERENCIA, simple ? "1" : "0");
			aplicar(frm);
		});
	}

	Object.keys(CAMPOS).forEach((doctype) => frappe.ui.form.on(doctype, { refresh: aplicar }));

	const permitido = (id) => !frappe.boot.page_info || !!frappe.boot.page_info[id];

	const barra = () => {
		// al arrancar puede no haber ruta todavía; un error aquí detendría la carga del escritorio
		const ruta = frappe.get_route();
		if (!ruta || !frappe.boot) return;
		frappe.dom.set_style(ESTILO, "melisa-formularios");
		let $barra = $("#melisa-barra");
		if (!$barra.length) {
			const $destino = $(".main-section").first();
			if (!$destino.length) return;
			$barra = $(`<nav id="melisa-barra" aria-label="Módulos"></nav>`).prependTo($destino);
			MODULOS.filter(([id]) => permitido(id)).forEach(([id, texto, icono]) => {
				$(`<button type="button" data-modulo="${id}">${frappe.utils.icon(icono, "md")}<span>${texto}</span></button>`)
					.appendTo($barra)
					.on("click", () => frappe.set_route(id));
			});
		}
		const actual = ruta[0] || "inicio";
		$barra.find("button").each((_, el) => $(el).toggleClass("active", el.dataset.modulo === actual));
	};
	frappe.router.on("change", barra);
	$(document).on("app_ready", barra);
})();
