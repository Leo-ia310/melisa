"""Resumen para la declaración mensual (IVA, retenciones, anticipo de IR e IMI).

Es un borrador de cifras tomadas del libro mayor; no sustituye el formulario de la DGI.
"""

import frappe
from frappe.query_builder.functions import Sum
from frappe.utils import flt, getdate

IVA_DEBITO = "Impuesto al Valor Agregado por Pagar"


def execute(filters=None):
	f = frappe._dict(filters or {})
	frappe.has_permission("GL Entry", "read", throw=True)
	frappe.has_permission("Company", "read", doc=f.company, throw=True)
	movimientos = movimientos_por_cuenta(f.company, getdate(f.from_date), getdate(f.to_date))

	def suma(condicion, acreedor=False):
		total = sum(m.debit - m.credit for m in movimientos if condicion(m))
		return flt(-total if acreedor else total, 2)

	filas = []

	def fila(concepto, monto=None, negrita=0, sangria=1):
		filas.append({"concepto": concepto, "monto": monto, "bold": negrita, "indent": sangria})

	debito = suma(lambda m: m.account_name.startswith(IVA_DEBITO), acreedor=True)
	acreditable = [m for m in movimientos if m.account_name.startswith("IVA Acreditable")]
	credito = flt(sum(m.debit - m.credit for m in acreditable), 2)
	fila("IVA", negrita=1, sangria=0)
	fila("Débito fiscal (IVA cobrado)", debito)
	fila("Crédito fiscal (IVA acreditable)", credito)
	fila("IVA a pagar (si es negativo, saldo a favor)", flt(debito - credito, 2), 1)

	fila("Retenciones efectuadas a terceros (a enterar)", negrita=1, sangria=0)
	total_retenido = 0
	for m in movimientos:
		if m.account_name.startswith(("Retención", "Otras Retenciones")) and m.root_type == "Liability":
			monto = flt(m.credit - m.debit, 2)
			total_retenido += monto
			if monto:
				fila(m.account_name, monto)
	fila("Total retenciones por enterar", flt(total_retenido, 2), 1)

	ingresos = suma(lambda m: m.root_type == "Income", acreedor=True)
	anticipo = flt(ingresos * flt(f.tasa_pmd) / 100, 2)
	sufridas = suma(lambda m: m.account_name.startswith(("Retención por V/", "Retención Operaciones Tarjeta")))
	fila("Anticipo de IR o pago mínimo definitivo", negrita=1, sangria=0)
	fila("Ingresos brutos del periodo", ingresos)
	fila(f"Cuota {flt(f.tasa_pmd):g} % sobre ingresos", anticipo)
	fila("Menos: retenciones que le efectuaron", sufridas)
	fila("Anticipo a pagar", flt(max(0, anticipo - sufridas), 2), 1)

	fila("Impuesto municipal sobre ingresos (alcaldía)", negrita=1, sangria=0)
	fila(f"Cuota {flt(f.tasa_imi):g} % sobre ingresos", flt(ingresos * flt(f.tasa_imi) / 100, 2), 1)

	moneda = frappe.get_cached_value("Company", f.company, "default_currency")
	columnas = [
		{"fieldname": "concepto", "label": "Concepto", "fieldtype": "Data", "width": 420},
		{"fieldname": "monto", "label": "Monto", "fieldtype": "Currency", "options": moneda, "width": 180},
	]
	aviso = "Cifras de apoyo: confirme las tasas y los formatos con su contador antes de declarar."
	return columnas, filas, aviso


def movimientos_por_cuenta(company, desde, hasta):
	gle, cuenta = frappe.qb.DocType("GL Entry"), frappe.qb.DocType("Account")
	filas = (
		frappe.qb.from_(gle)
		.inner_join(cuenta)
		.on(cuenta.name == gle.account)
		.select(
			cuenta.account_name,
			cuenta.root_type,
			Sum(gle.debit).as_("debit"),
			Sum(gle.credit).as_("credit"),
		)
		.where((gle.company == company) & (gle.is_cancelled == 0))
		.where(gle.posting_date.between(desde, hasta))
		.where(gle.voucher_type != "Period Closing Voucher")
		.groupby(cuenta.name, cuenta.account_name, cuenta.root_type)
		.run(as_dict=True)
	)
	for f in filas:
		f.debit, f.credit = flt(f.debit), flt(f.credit)
	return filas
