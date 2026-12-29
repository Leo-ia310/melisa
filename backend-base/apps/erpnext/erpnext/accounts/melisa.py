"""Datos de las pantallas de módulo de MELISA.

El navegador solo elige una vista por su nombre; el documento, los campos y los
filtros se definen aquí. Los permisos se aplican con `frappe.get_list`.
"""

import frappe
from frappe.query_builder.functions import Sum
from frappe.utils import cint, flt

PAGE_LENGTH = 50

DOC_STATUS = {"draft": [["docstatus", "=", 0]], "posted": [["docstatus", "=", 1]], "cancelled": [["docstatus", "=", 2]]}
INVOICE_STATUS = {
	"draft": [["docstatus", "=", 0]],
	"pending": [["docstatus", "=", 1], ["outstanding_amount", ">", 0]],
	"overdue": [["docstatus", "=", 1], ["status", "like", "Overdue%"]],
	"paid": [["docstatus", "=", 1], ["status", "=", "Paid"]],
	"cancelled": [["docstatus", "=", 2]],
}
PARTY_STATUS = {"active": [["disabled", "=", 0]], "disabled": [["disabled", "=", 1]]}


def sum_posted(rows, field):
	return sum(flt(r[field]) for r in rows if r.docstatus == 1)


def invoice_totals(rows, company):
	currency = frappe.get_cached_value("Company", company, "default_currency")
	outstanding = sum(
		flt(r.outstanding_amount) * (1 if r.party_account_currency == currency else flt(r.conversion_rate))
		for r in rows
		if r.docstatus == 1
	)
	return [["Total contabilizado", sum_posted(rows, "base_grand_total")], ["Saldo pendiente", outstanding]]


def gl_balances(company, group_field, values, party_type=None):
	"""Saldo deudor (débito menos crédito) por cuenta o por tercero."""
	if not values or not frappe.has_permission("GL Entry", "read"):
		return None
	gl = frappe.qb.DocType("GL Entry")
	field = gl[group_field]
	query = (
		frappe.qb.from_(gl)
		.select(field, Sum(gl.debit) - Sum(gl.credit))
		.where((gl.company == company) & (gl.is_cancelled == 0) & field.isin(values))
		.groupby(field)
	)
	if party_type:
		query = query.where(gl.party_type == party_type)
	return {key: flt(value) for key, value in query.run()}


def party_balances(rows, matches, company):
	party_type = "Customer" if rows and "customer_name" in rows[0] else "Supplier"
	balances = gl_balances(company, "party", [m.name for m in matches], party_type)
	if balances is None:
		return []
	sign = 1 if party_type == "Customer" else -1
	for row in rows:
		row.balance = sign * balances.get(row.name, 0)
	label = "Por cobrar" if party_type == "Customer" else "Por pagar"
	return [[label, sign * sum(balances.values())]]


def account_balances(rows, matches, company):
	balances = gl_balances(company, "account", [m.name for m in matches])
	if balances is None:
		return []
	for row in rows:
		row.balance = balances.get(row.name, 0)
	return [["Saldo total", sum(balances.values())]]


def item_stock_and_price(rows, matches, company):
	names = [r.name for r in rows]
	if not names:
		return
	if frappe.has_permission("Bin", "read"):
		warehouses = frappe.get_all("Warehouse", filters={"company": company}, pluck="name")
		stock = {}
		for b in frappe.get_all(
			"Bin",
			filters={"item_code": ["in", names], "warehouse": ["in", warehouses or [""]]},
			fields=["item_code", "actual_qty"],
		):
			stock[b.item_code] = stock.get(b.item_code, 0) + flt(b.actual_qty)
		for row in rows:
			row.qty = stock.get(row.name, 0) if row.is_stock_item else None
	if frappe.has_permission("Item Price", "read"):
		currency = frappe.get_cached_value("Company", company, "default_currency")
		prices = {}
		for p in frappe.get_list(
			"Item Price",
			filters={"item_code": ["in", names], "selling": 1, "currency": currency},
			fields=["item_code", "price_list_rate"],
			order_by="valid_from asc",
			limit_page_length=0,
		):
			prices[p.item_code] = p.price_list_rate
		for row in rows:
			row.price = prices.get(row.name)


def invoice_view(doctype, party, reference, is_return):
	return {
		"doctype": doctype,
		"fields": [
			"name", "posting_date", "due_date", party, f"{party}_name", "payment_terms_template",
			reference, "currency", "grand_total", "status", "docstatus", "is_return",
		],
		"search": ["name", f"{party}_name", reference],
		"filters": [["is_return", "=", is_return]],
		"date": "posting_date",
		"status": INVOICE_STATUS,
		"totals": invoice_totals,
	}


def payment_view(payment_type):
	return {
		"doctype": "Payment Entry",
		"fields": [
			"name", "posting_date", "payment_type", "party_name", "mode_of_payment", "reference_no",
			"paid_amount", "paid_from_account_currency", "base_paid_amount", "docstatus",
		],
		"search": ["name", "party_name", "reference_no"],
		"filters": [["payment_type", "=", payment_type]] if payment_type else [],
		"date": "posting_date",
		"status": DOC_STATUS,
		"totals": lambda rows, company: [["Total contabilizado", sum_posted(rows, "base_paid_amount")]],
		"total_fields": ["base_paid_amount"],
	}


def party_view(doctype, name_field, group_field):
	return {
		"doctype": doctype,
		"fields": ["name", name_field, "tax_id", group_field, "mobile_no", "email_id", "disabled"],
		"search": ["name", name_field, "tax_id"],
		"status": PARTY_STATUS,
		"company": False,
		"order_by": f"{name_field} asc",
		"enrich": party_balances,
	}


VIEWS = {
	"facturas": invoice_view("Sales Invoice", "customer", "po_no", 0),
	"devoluciones_venta": invoice_view("Sales Invoice", "customer", "po_no", 1),
	"compras": invoice_view("Purchase Invoice", "supplier", "bill_no", 0),
	"devoluciones_compra": invoice_view("Purchase Invoice", "supplier", "bill_no", 1),
	"clientes": party_view("Customer", "customer_name", "customer_group"),
	"proveedores": party_view("Supplier", "supplier_name", "supplier_group"),
	"cobros": payment_view("Receive"),
	"pagos": payment_view("Pay"),
	"movimientos_dinero": payment_view(None),
	"productos": {
		"doctype": "Item",
		"fields": ["name", "item_name", "item_group", "stock_uom", "is_stock_item", "disabled"],
		"search": ["name", "item_name", "item_group"],
		"status": {**PARTY_STATUS, "stock": [["is_stock_item", "=", 1]], "service": [["is_stock_item", "=", 0]]},
		"company": False,
		"order_by": "item_name asc",
		"enrich": item_stock_and_price,
	},
	"movimientos_inventario": {
		"doctype": "Stock Entry",
		"fields": ["name", "posting_date", "stock_entry_type", "total_incoming_value", "total_outgoing_value", "docstatus"],
		"search": ["name", "stock_entry_type"],
		"date": "posting_date",
		"status": DOC_STATUS,
	},
	"cuentas_dinero": {
		"doctype": "Account",
		"fields": ["name", "account_name", "account_number", "account_type", "account_currency", "disabled"],
		"search": ["name", "account_name", "account_number"],
		"filters": [["account_type", "in", ["Bank", "Cash"]], ["is_group", "=", 0]],
		"status": PARTY_STATUS,
		"order_by": "name asc",
		"enrich": account_balances,
	},
	"asientos": {
		"doctype": "Journal Entry",
		"fields": ["name", "posting_date", "voucher_type", "user_remark", "cheque_no", "total_debit", "docstatus"],
		"search": ["name", "user_remark", "cheque_no"],
		"date": "posting_date",
		"status": DOC_STATUS,
		"totals": lambda rows, company: [["Total contabilizado", sum_posted(rows, "total_debit")]],
		"total_fields": ["total_debit"],
	},
}


@frappe.whitelist()
def get_view(
	view: str,
	company: str,
	search: str | None = None,
	from_date: str | None = None,
	to_date: str | None = None,
	status: str | None = None,
	start: int = 0,
):
	config = VIEWS.get(view)
	if not config:
		frappe.throw("Vista desconocida")
	frappe.has_permission("Company", "read", company, throw=True)

	filters = list(config.get("filters", []))
	if config.get("company", True):
		filters.append(["company", "=", company])
	if config.get("date"):
		if from_date:
			filters.append([config["date"], ">=", from_date])
		if to_date:
			filters.append([config["date"], "<=", to_date])
	filters += config["status"].get(status, [])

	or_filters = None
	if search:
		term = f"%{search.strip()}%"
		or_filters = [[field, "like", term] for field in config["search"]]

	query = {"filters": filters, "or_filters": or_filters}
	order_by = config.get("order_by") or f"{config['date']} desc, name desc"
	rows = frappe.get_list(
		config["doctype"],
		fields=config["fields"],
		order_by=order_by,
		limit_start=cint(start),
		limit_page_length=PAGE_LENGTH,
		**query,
	)

	# totales del filtro completo, no solo de la página visible
	extra = config.get("total_fields")
	if config.get("totals") is invoice_totals:
		extra = ["base_grand_total", "outstanding_amount", "conversion_rate", "party_account_currency"]
	matches = frappe.get_list(
		config["doctype"],
		fields=["name", *(["docstatus", *extra] if extra else [])],
		limit_page_length=0,
		**query,
	)

	totals = config["totals"](matches, company) if config.get("totals") else []
	if config.get("enrich"):
		totals = config["enrich"](rows, matches, company) or totals

	return {
		"rows": rows,
		"count": len(matches),
		"currency": frappe.get_cached_value("Company", company, "default_currency"),
		"totals": totals,
	}
