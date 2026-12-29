import frappe


def execute():
	"""La pantalla de inicio es el menú de módulos de MELISA."""
	frappe.db.set_default("desktop:home_page", "inicio")
