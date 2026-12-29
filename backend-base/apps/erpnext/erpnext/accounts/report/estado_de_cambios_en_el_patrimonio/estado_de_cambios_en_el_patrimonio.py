"""Estado de cambios en el patrimonio (NIIF para las PYMES, seccion 6), comparativo.

Los asientos de cierre se ignoran: el resultado se calcula desde las cuentas de
ingresos y gastos, y se presenta dentro de resultados acumulados.
"""

import frappe
from frappe import _
from frappe.query_builder.functions import Sum
from frappe.utils import add_days, add_years, flt, getdate

COMPONENTS = [
	("capital", "Capital", "Share Capital"),
	("reservas", "Reservas y donaciones", "Reserves and Surplus"),
	("resultados", "Resultados acumulados", "Retained Earnings"),
]
DIVIDENDS = "Dividendos Declarados"
ADJUSTMENTS = "Ajustes a Periodos Anteriores"


def execute(filters=None):
	filters = frappe._dict(filters or {})
	frappe.has_permission("GL Entry", "read", throw=True)
	frappe.has_permission("Company", "read", doc=filters.company, throw=True)

	start, end = frappe.db.get_value(
		"Fiscal Year", filters.fiscal_year, ["year_start_date", "year_end_date"]
	)
	start, end = getdate(start), getdate(end)

	data = []
	for first, last in ((add_years(start, -1), add_days(start, -1)), (start, end)):
		data += build_rows(
			get_balances(filters.company, None, add_days(first, -1)),
			get_balances(filters.company, first, last),
			first,
			last,
		)

	return get_columns(filters.company), data


def get_balances(company, from_date, to_date):
	"""Saldo acreedor (credito - debito) por cuenta de patrimonio y resultado."""
	gle = frappe.qb.DocType("GL Entry")
	account = frappe.qb.DocType("Account")
	query = (
		frappe.qb.from_(gle)
		.inner_join(account)
		.on(account.name == gle.account)
		.select(
			account.account_name,
			account.account_category,
			account.root_type,
			Sum(gle.credit - gle.debit).as_("amount"),
		)
		.where(gle.company == company)
		.where(gle.is_cancelled == 0)
		.where(gle.voucher_type != "Period Closing Voucher")
		.where(account.root_type.isin(["Equity", "Income", "Expense"]))
		.where(gle.posting_date <= to_date)
		.groupby(account.name, account.account_name, account.account_category, account.root_type)
	)
	if from_date:
		query = query.where(gle.posting_date >= from_date)

	return query.run(as_dict=True)


def split(balances):
	"""Reparte los saldos en (resultado, dividendos, ajustes, resto) por componente."""
	out = {key: {"result": 0.0, "dividends": 0.0, "adjustments": 0.0, "other": 0.0} for key, _l, _c in COMPONENTS}
	by_category = {category: key for key, _l, category in COMPONENTS}

	for row in balances:
		amount = flt(row["amount"])
		if row["root_type"] in ("Income", "Expense"):
			out["resultados"]["result"] += amount
			continue

		# una cuenta de patrimonio sin categoria no debe desaparecer del total
		key = by_category.get(row["account_category"], "resultados")
		if row["account_name"].startswith(DIVIDENDS):
			out[key]["dividends"] += amount
		elif row["account_name"].startswith(ADJUSTMENTS):
			out[key]["adjustments"] += amount
		else:
			out[key]["other"] += amount

	return out


def build_rows(opening, movement, first, last):
	opening, movement = split(opening), split(movement)
	lines = [
		(f"Saldo al {frappe.format(first, 'Date')}", {k: sum(v.values()) for k, v in opening.items()}, 1),
		("Ajustes a periodos anteriores", {k: v["adjustments"] for k, v in movement.items()}, 0),
		("Resultado integral total del periodo", {k: v["result"] for k, v in movement.items()}, 0),
		("Dividendos", {k: v["dividends"] for k, v in movement.items()}, 0),
		("Aportes y otros movimientos", {k: v["other"] for k, v in movement.items()}, 0),
		(
			f"Saldo al {frappe.format(last, 'Date')}",
			{k: sum(opening[k].values()) + sum(movement[k].values()) for k in opening},
			1,
		),
	]

	rows = []
	for label, values, bold in lines:
		row = {"concept": label, "bold": bold, **{k: flt(v, 2) for k, v in values.items()}}
		row["total"] = flt(sum(values.values()), 2)
		rows.append(row)

	return rows


def get_columns(company):
	currency = frappe.get_cached_value("Company", company, "default_currency")
	columns = [{"fieldname": "concept", "label": "Concepto", "fieldtype": "Data", "width": 320}]
	for fieldname, label in [(k, label) for k, label, _c in COMPONENTS] + [("total", _("Total"))]:
		columns.append(
			{"fieldname": fieldname, "label": label, "fieldtype": "Currency", "options": currency, "width": 170}
		)

	return columns
