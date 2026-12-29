# Copyright (c) 2026, MELISA
# License: GNU General Public License v3. See license.txt
"""Juego completo de estados financieros con sus notas (NIIF para las PYMES)."""

import frappe
from frappe.model.document import Document
from frappe.query_builder.functions import Sum
from frappe.utils import add_years, flt

CATEGORIAS = {
	"Cash and Cash Equivalents": "Efectivo y equivalentes al efectivo",
	"Cost of Goods Sold": "Costo de ventas",
	"Current Tax Liabilities": "Impuestos indirectos y retenciones por pagar",
	"Finance Costs": "Costos financieros",
	"Intangible Assets": "Activos intangibles",
	"Investment Income": "Ingresos financieros y de inversiones",
	"Long-term Borrowings": "Préstamos a largo plazo",
	"Long-term Investments": "Inversiones a largo plazo",
	"Long-term Provisions": "Provisiones a largo plazo",
	"Operating Expenses": "Otros gastos de operación",
	"Other Current Assets": "Otros activos corrientes",
	"Other Current Liabilities": "Otros pasivos corrientes",
	"Other Direct Costs": "Otros costos directos",
	"Other Non-current Assets": "Otros activos no corrientes",
	"Other Non-current Liabilities": "Otros pasivos no corrientes",
	"Other Operating Income": "Otros ingresos de operación",
	"Other Payables": "Otras cuentas por pagar",
	"Other Receivables": "Otras cuentas por cobrar",
	"Reserves and Surplus": "Reservas y donaciones",
	"Revenue from Operations": "Ingresos de actividades ordinarias",
	"Share Capital": "Capital social",
	"Short-term Borrowings": "Préstamos a corto plazo",
	"Short-term Investments": "Inversiones a corto plazo",
	"Short-term Provisions": "Provisiones a corto plazo",
	"Stock Assets": "Inventarios",
	"Tangible Assets": "Propiedades, planta y equipo",
	"Tax Expense": "Gasto por impuesto a las ganancias",
	"Trade Payables": "Proveedores y cuentas comerciales por pagar",
	"Trade Receivables": "Clientes y cuentas comerciales por cobrar",
	"Investment Property": "Propiedades de inversión",
	"Current Tax Assets": "Activos por impuestos corrientes",
	"Deferred Tax Assets": "Activos por impuestos diferidos",
	"Current Income Tax Liabilities": "Impuesto a las ganancias por pagar",
	"Deferred Tax Liabilities": "Pasivos por impuestos diferidos",
	"Employee Benefit Obligations": "Obligaciones por beneficios a empleados",
	"Contract Liabilities": "Anticipos de clientes",
	"Lease Liabilities": "Obligaciones por arrendamiento",
	"Retained Earnings": "Resultados acumulados",
	"Selling Expenses": "Gastos de ventas",
	"Administrative Expenses": "Gastos de administración",
}

# orden de las notas: activos, pasivos, patrimonio, ingresos y gastos
ORDEN = [
	"Cash and Cash Equivalents", "Trade Receivables", "Other Receivables", "Stock Assets", "Short-term Investments",
	"Current Tax Assets", "Other Current Assets", "Tangible Assets", "Investment Property", "Intangible Assets",
	"Long-term Investments", "Deferred Tax Assets", "Other Non-current Assets", "Trade Payables", "Other Payables",
	"Short-term Borrowings", "Current Income Tax Liabilities", "Current Tax Liabilities", "Employee Benefit Obligations",
	"Contract Liabilities", "Short-term Provisions", "Other Current Liabilities", "Long-term Borrowings",
	"Lease Liabilities", "Long-term Provisions", "Deferred Tax Liabilities", "Other Non-current Liabilities",
	"Share Capital", "Reserves and Surplus", "Retained Earnings", "Revenue from Operations", "Cost of Goods Sold",
]

ESTADOS = [
	("Estado de situación financiera", "balance_sheet", "NIIF PYMES - Situación Financiera"),
	("Estado del resultado integral", "profit_and_loss_statement", "NIIF PYMES - Resultado Integral"),
	("Estado de cambios en el patrimonio", None, None),
	("Estado de flujos de efectivo", "cash_flow", "NIIF PYMES - Flujos de Efectivo"),
]

POLITICAS = """<p><b>Declaración de cumplimiento.</b> Los estados financieros se han preparado de acuerdo con la
Norma Internacional de Información Financiera para las Pequeñas y Medianas Entidades (NIIF para las PYMES).</p>
<p><b>Base de medición.</b> Costo histórico. Moneda funcional y de presentación: córdoba.</p>
<p><b>Ingresos.</b> Se reconocen cuando se transfiere el bien o se presta el servicio.</p>
<p><b>Inventarios.</b> Al menor entre el costo (PEPS o promedio ponderado) y el precio de venta menos los gastos para vender.</p>
<p><b>Propiedades, planta y equipo.</b> Costo menos depreciación acumulada y deterioro; depreciación en línea recta.</p>
<p><b>Cuentas por cobrar.</b> Al importe facturado menos la estimación por incobrabilidad.</p>
<p><b>Impuesto a las ganancias.</b> Comprende el impuesto corriente y el diferido.</p>"""


class NotasEstadosFinancieros(Document):
	# begin: auto-generated types
	# end: auto-generated types

	def before_insert(self):
		if not self.politicas:
			self.politicas = POLITICAS

	def juego_completo(self):
		self.check_permission("read")
		inicio, fin = frappe.db.get_value("Fiscal Year", self.fiscal_year, ["year_start_date", "year_end_date"])
		return frappe._dict(
			ruc=frappe.db.get_value("Company", self.company, "tax_id"),
			moneda=frappe.get_cached_value("Company", self.company, "default_currency"),
			estados=[self.estado(*e) for e in ESTADOS],
			notas=desglose(self.company, inicio, fin),
		)

	def estado(self, titulo, informe, plantilla):
		if not informe:
			return self.patrimonio(titulo)

		anterior = frappe.db.get_value(
			"Fiscal Year",
			{"year_end_date": ["<", frappe.db.get_value("Fiscal Year", self.fiscal_year, "year_start_date")]},
			"name",
			order_by="year_end_date desc",
		)
		desde = anterior or self.fiscal_year
		filtros = frappe._dict(
			company=self.company,
			report_template=plantilla,
			filter_based_on="Fiscal Year",
			from_fiscal_year=desde,
			to_fiscal_year=self.fiscal_year,
			period_start_date=frappe.db.get_value("Fiscal Year", desde, "year_start_date"),
			period_end_date=frappe.db.get_value("Fiscal Year", self.fiscal_year, "year_end_date"),
			periodicity="Yearly",
			show_account_details="Summary",
		)
		ejecutar = frappe.get_attr(f"erpnext.accounts.report.{informe}.{informe}.execute")
		columnas, datos = ejecutar(filtros)[:2]
		valores = [c for c in columnas if c.get("fieldtype") in ("Currency", "Float", "Percent")]
		filas = []
		for d in datos:
			concepto = d.get("account_name") or d.get("section") or d.get("account") or ""
			if not concepto:
				continue
			filas.append(
				frappe._dict(
					concepto=concepto,
					sangria=int(d.get("indent") or 0),
					negrita=bool(d.get("bold")),
					valores=[d.get(c["fieldname"]) for c in valores],
				)
			)
		# los encabezados de sección no llevan importe
		for fila, siguiente in zip(filas, filas[1:]):
			if siguiente.sangria > fila.sangria and not any(fila.valores):
				fila.valores = [None] * len(fila.valores)
		return frappe._dict(titulo=titulo, columnas=[c.get("label") for c in valores], filas=filas)

	def patrimonio(self, titulo):
		from erpnext.accounts.report.estado_de_cambios_en_el_patrimonio.estado_de_cambios_en_el_patrimonio import (
			execute,
		)

		columnas, datos = execute({"company": self.company, "fiscal_year": self.fiscal_year})
		return frappe._dict(
			titulo=titulo,
			columnas=[c["label"] for c in columnas[1:]],
			filas=[
				frappe._dict(
					concepto=d["concept"],
					sangria=0,
					negrita=bool(d["bold"]),
					valores=[d[c["fieldname"]] for c in columnas[1:]],
				)
				for d in datos
			],
		)


def saldos(company, desde, hasta, tipos):
	"""{(categoría, cuenta): débito menos crédito}, sin asientos de cierre."""
	gle, cuenta = frappe.qb.DocType("GL Entry"), frappe.qb.DocType("Account")
	consulta = (
		frappe.qb.from_(gle)
		.inner_join(cuenta)
		.on(cuenta.name == gle.account)
		.select(cuenta.account_category, cuenta.account_name, cuenta.root_type, Sum(gle.debit - gle.credit))
		.where((gle.company == company) & (gle.is_cancelled == 0) & (gle.posting_date <= hasta))
		.where(gle.voucher_type != "Period Closing Voucher")
		.where(cuenta.root_type.isin(tipos))
		.groupby(cuenta.account_category, cuenta.account_name, cuenta.root_type)
	)
	if desde:
		consulta = consulta.where(gle.posting_date >= desde)
	# pasivos, patrimonio e ingresos se presentan en positivo
	return {
		(categoria or "Sin categoría", nombre): flt(monto) * (1 if raiz in ("Asset", "Expense") else -1)
		for categoria, nombre, raiz, monto in consulta.run()
	}


def desglose(company, inicio, fin):
	"""Una nota por categoría de cuenta, con el año anterior."""

	def periodo(desde, hasta):
		datos = saldos(company, None, hasta, ["Asset", "Liability", "Equity"])
		datos.update(saldos(company, desde, hasta, ["Income", "Expense"]))
		return datos

	actual = periodo(inicio, fin)
	anterior = periodo(add_years(inicio, -1), add_years(fin, -1))
	notas = {}
	def orden(clave):
		categoria = clave[0]
		return (ORDEN.index(categoria) if categoria in ORDEN else len(ORDEN), categoria, clave[1])

	for categoria, nombre in sorted(set(actual) | set(anterior), key=orden):
		a, b = flt(actual.get((categoria, nombre)), 2), flt(anterior.get((categoria, nombre)), 2)
		if not a and not b:
			continue
		nota = notas.setdefault(
			categoria, frappe._dict(titulo=CATEGORIAS.get(categoria, categoria), filas=[], actual=0.0, anterior=0.0)
		)
		nota.filas.append(frappe._dict(cuenta=nombre, actual=a, anterior=b))
		nota.actual += a
		nota.anterior += b
	return list(notas.values())
