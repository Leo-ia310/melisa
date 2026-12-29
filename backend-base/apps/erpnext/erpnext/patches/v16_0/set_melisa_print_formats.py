import frappe


def execute():
	"""ERPNext fija sus formatos con un Property Setter, que pasa por encima del DocType."""
	for doctype, print_format in (("Sales Invoice", "Factura Nicaragua"), ("Payment Entry", "Comprobante de Caja")):
		name = f"{doctype}-main-default_print_format"
		if frappe.db.exists("Property Setter", name):
			frappe.db.set_value("Property Setter", name, "value", print_format)
			frappe.clear_cache(doctype=doctype)
