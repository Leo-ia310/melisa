"""Datos de la pantalla de Facturación."""

import frappe
from frappe.utils import cint, flt

PAGE_LENGTH = 50


@frappe.whitelist()
def get_invoices(
	company: str,
	is_return: int = 0,
	search: str | None = None,
	from_date: str | None = None,
	to_date: str | None = None,
	status: str | None = None,
	start: int = 0,
):
	"""Facturas (o devoluciones) visibles para el usuario, con totales del filtro completo."""
	filters = [["company", "=", company], ["is_return", "=", cint(is_return)]]
	if from_date:
		filters.append(["posting_date", ">=", from_date])
	if to_date:
		filters.append(["posting_date", "<=", to_date])

	if status == "draft":
		filters.append(["docstatus", "=", 0])
	elif status == "pending":
		filters += [["docstatus", "=", 1], ["outstanding_amount", ">", 0]]
	elif status == "overdue":
		filters += [["docstatus", "=", 1], ["status", "like", "Overdue%"]]
	elif status == "paid":
		filters += [["docstatus", "=", 1], ["status", "=", "Paid"]]
	elif status == "cancelled":
		filters.append(["docstatus", "=", 2])

	or_filters = None
	if search:
		term = f"%{search.strip()}%"
		or_filters = [[field, "like", term] for field in ("name", "customer_name", "po_no")]

	rows = frappe.get_list(
		"Sales Invoice",
		filters=filters,
		or_filters=or_filters,
		fields=[
			"name",
			"posting_date",
			"due_date",
			"customer",
			"customer_name",
			"payment_terms_template",
			"po_no",
			"currency",
			"grand_total",
			"status",
			"docstatus",
		],
		order_by="posting_date desc, name desc",
		limit_start=cint(start),
		limit_page_length=PAGE_LENGTH,
	)

	# get_list ya aplicó los permisos sobre las facturas
	sellers = {}
	if rows:
		for row in frappe.get_all(
			"Sales Team",
			filters={"parenttype": "Sales Invoice", "parent": ["in", [r.name for r in rows]]},
			fields=["parent", "sales_person"],
			order_by="idx",
		):
			sellers.setdefault(row.parent, []).append(row.sales_person)
	for row in rows:
		row.seller = ", ".join(sellers.get(row.name, []))

	amounts = frappe.get_list(
		"Sales Invoice",
		filters=filters,
		or_filters=or_filters,
		fields=["docstatus", "base_grand_total", "outstanding_amount", "conversion_rate", "party_account_currency"],
		limit_page_length=0,
	)
	currency = frappe.get_cached_value("Company", company, "default_currency")
	posted = [a for a in amounts if a.docstatus == 1]

	return {
		"rows": rows,
		"page_length": PAGE_LENGTH,
		"currency": currency,
		"count": len(amounts),
		"total": sum(flt(a.base_grand_total) for a in posted),
		"outstanding": sum(
			flt(a.outstanding_amount)
			* (1 if a.party_account_currency == currency else flt(a.conversion_rate))
			for a in posted
		),
	}
