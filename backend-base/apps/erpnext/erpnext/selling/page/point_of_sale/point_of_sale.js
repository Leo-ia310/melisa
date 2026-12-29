frappe.provide("erpnext.PointOfSale");

frappe.pages["point-of-sale"].on_page_load = function (wrapper) {
	frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Point of Sale"),
		single_column: true,
		hide_sidebar: true,
	});

	frappe.require("point-of-sale.bundle.js", function () {
		// Adaptación de presentación sobre el bundle base; no cambia operaciones.
		erpnext.PointOfSale.Controller.prototype.set_opening_entry_status = function () {
			this.page.set_title_sub(`<span class="indicator orange"><a class="text-muted" href="#Form/POS%20Opening%20Entry/${encodeURIComponent(this.pos_opening)}">Abierto el ${frappe.datetime.str_to_user(this.pos_opening_time)}</a></span>`);
		};
		wrapper.pos = new erpnext.PointOfSale.Controller(wrapper);
		window.cur_pos = wrapper.pos;
	});
};

frappe.pages["point-of-sale"].refresh = function (wrapper) {
	if (document.scannerDetectionData) {
		onScan.detachFrom(document);
		wrapper.pos.wrapper.html("");
		wrapper.pos.check_opening_entry();
	} else if (wrapper.pos && !wrapper.pos.pos_opening) {
		// left before opening an entry: ask again
		wrapper.pos.check_opening_entry();
	}
};
