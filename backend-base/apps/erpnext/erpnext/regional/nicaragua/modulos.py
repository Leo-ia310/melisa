"""Oculta los módulos que un sistema contable para pymes no usa.

Solo afecta a menús, búsqueda e informes visibles: no borra datos ni código,
y se revierte desde la ficha de cada usuario.
"""

import frappe

OCULTOS = [
	"Manufacturing",
	"Projects",
	"CRM",
	"Support",
	"Quality Management",
	"Subcontracting",
	"Maintenance",
	"Telephony",
	"Portal",
	"Website",
	"ERPNext Integrations",
]


def ocultar(doc, method=None):
	"""Al crear un usuario."""
	existentes = set(frappe.get_all("Module Def", pluck="name"))
	ya = {fila.module for fila in doc.get("block_modules", [])}
	for modulo in OCULTOS:
		if modulo in existentes and modulo not in ya:
			doc.append("block_modules", {"module": modulo})
