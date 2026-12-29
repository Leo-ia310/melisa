"""Categorías de retención en la fuente (Reglamento de la Ley 822). Tasas por confirmar."""

import frappe

CATEGORIAS = [
	# nombre, tasa, mínimo por factura, cuenta
	("Retención IR 2% Bienes y Servicios", 2, 1000, "Retención 2% por C/Bienes o P/Servicios"),
	("Retención IR 10% Servicios Profesionales", 10, 0, "Retención 10% Servicios Profesionales"),
]


def configurar(company):
	for nombre, tasa, minimo, cuenta in CATEGORIAS:
		account = frappe.db.get_value("Account", {"company": company, "account_name": cuenta, "is_group": 0})
		if not account:
			continue
		if frappe.db.exists("Tax Withholding Category", nombre):
			doc = frappe.get_doc("Tax Withholding Category", nombre)
			if any(a.company == company for a in doc.accounts):
				continue
		else:
			doc = frappe.new_doc("Tax Withholding Category")
			doc.name = doc.category_name = nombre
			doc.tax_deduction_basis = "Net Total"
			doc.disable_cumulative_threshold = 1
			doc.append(
				"rates",
				{"from_date": "2020-01-01", "to_date": "2035-12-31", "tax_withholding_rate": tasa, "single_threshold": minimo},
			)
		doc.append("accounts", {"company": company, "account": account})
		doc.save(ignore_permissions=True)
