import frappe

from erpnext.regional.nicaragua.modulos import ocultar


def execute():
	for name in frappe.get_all("User", filters={"user_type": "System User"}, pluck="name"):
		user = frappe.get_doc("User", name)
		antes = len(user.block_modules)
		ocultar(user)
		for fila in user.block_modules[antes:]:
			fila.db_insert()
	frappe.clear_cache()
