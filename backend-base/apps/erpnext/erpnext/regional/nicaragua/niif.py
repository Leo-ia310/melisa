"""Reglas de la NIIF para las PYMES aplicables a Nicaragua."""

import frappe


def prohibir_lifo(doc, method=None):
	"""La sección 13 solo admite identificación específica, PEPS y promedio ponderado."""
	if doc.get("valuation_method") != "LIFO":
		return
	if doc.doctype == "Company":
		aplica = doc.country == "Nicaragua"
	else:
		# artículos y configuración de inventario son comunes a todas las empresas
		aplica = frappe.db.exists("Company", {"country": "Nicaragua"})
	if aplica:
		frappe.throw("La NIIF para las PYMES no permite valorar inventarios por LIFO (UEPS). Use PEPS o promedio móvil.")
