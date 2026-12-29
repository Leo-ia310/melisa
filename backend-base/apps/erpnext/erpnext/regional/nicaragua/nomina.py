"""Planilla de Nicaragua sobre HRMS: INSS, INATEC, IR de rentas del trabajo y prestaciones.

Las tasas provienen de fuentes no oficiales y deben confirmarse antes de pagar.
"""

import frappe
from frappe.utils import cint, flt

# Ley 822, art. 23: (desde, hasta, porcentaje sobre el exceso)
TABLA_IR = [(0, 100000, 0), (100000.01, 200000, 15), (200000.01, 350000, 20), (350000.01, 500000, 25), (500000.01, 0, 30)]


def ir_anual(renta_neta):
	"""Impuesto anual sobre la renta neta del trabajo."""
	impuesto = 0.0
	for desde, hasta, porcentaje in TABLA_IR:
		piso = int(desde)
		techo = hasta or renta_neta
		if renta_neta > piso:
			impuesto += (min(renta_neta, techo) - piso) * porcentaje / 100
	return flt(impuesto, 2)


def cuenta(company, nombre, raiz, padre_como, categoria=None):
	"""Cuenta del catálogo; la crea junto a `padre_como` si la empresa es anterior."""
	encontrada = frappe.db.get_value("Account", {"company": company, "account_name": nombre, "is_group": 0})
	if encontrada:
		return encontrada
	padre = frappe.db.get_value("Account", {"company": company, "account_name": padre_como}, "parent_account")
	if not padre:
		frappe.throw(f"La empresa no usa el catálogo NIIF de Nicaragua: falta {padre_como}.")
	categoria = categoria or frappe.db.get_value(
		"Account", {"company": company, "account_name": padre_como}, "account_category"
	)
	return (
		frappe.get_doc(
			{
				"doctype": "Account",
				"company": company,
				"account_name": nombre,
				"parent_account": padre,
				"root_type": raiz,
				"account_category": categoria,
			}
		)
		.insert(ignore_permissions=True)
		.name
	)


@frappe.whitelist(methods=["POST"])
def configurar(company: str, anio: int, grande: int = 0, inss_laboral: float = 7, inss_patronal: float = 0):
	"""Crea componentes, tabla de IR, período y estructura salarial mensual."""
	frappe.only_for(("System Manager", "HR Manager"))
	frappe.has_permission("Company", "write", company, throw=True)
	if "hrms" not in frappe.get_installed_apps():
		frappe.throw("Instale Frappe HR para usar la planilla.")

	anio = cint(anio)
	patronal = flt(inss_patronal) or (22.5 if cint(grande) else 21.5)
	gasto_sueldos = cuenta(company, "Gastos por Salarios y Otras Compensaciones", "Expense", "Gastos por Salarios y Otras Compensaciones")
	por_pagar = cuenta(company, "Salarios por Pagar", "Liability", "Salarios por Pagar")

	# HRMS exige que la cuenta de nómina por pagar sea de tipo "Payable"
	if frappe.db.get_value("Account", por_pagar, "account_type") != "Payable":
		frappe.db.set_value("Account", por_pagar, "account_type", "Payable")

	def pasivo(nombre):
		return cuenta(company, nombre, "Liability", "Aguinaldo por Pagar")

	def gasto(nombre):
		return cuenta(company, nombre, "Expense", "Inatec")

	ganancia = componente(company, "Salario Básico", "SB", "Earning", gasto_sueldos, is_tax_applicable=1, depends_on_payment_days=1)
	deducciones = [
		componente(
			company, "INSS Laboral", "INSSL", "Deduction", pasivo("INSS por Pagar"),
			formula=f"gross_pay * {flt(inss_laboral)} / 100", exempted_from_income_tax=1,
		),
		componente(
			company, "IR Rentas del Trabajo", "IRT", "Deduction",
			cuenta(company, "Retención Rentas del Trabajo Tarifa Progresiva", "Liability", "Retención Rentas del Trabajo Tarifa Progresiva"),
			variable_based_on_taxable_salary=1, is_income_tax_component=1,
		),
	]
	aportes = [
		("INSS Patronal", "INSSP", patronal, gasto("INSS Patronal"), pasivo("INSS por Pagar")),
		("INATEC", "INATEC", 2, gasto("Inatec"), pasivo("INATEC por Pagar")),
		("Provisión Aguinaldo", "PAGUI", 8.3333, gasto("Aguinaldo"), pasivo("Aguinaldo por Pagar")),
		("Provisión Vacaciones", "PVAC", 8.3333, gasto("Vacaciones"), pasivo("Vacaciones por Pagar")),
		("Provisión Indemnización", "PINDE", 8.3333, gasto("Indemnización"), pasivo("Indemnización Laboral")),
	]
	patronales = [
		componente(company, nombre, abreviatura, "Employer Contribution", debe, haber, formula=f"gross_pay * {tasa} / 100")
		for nombre, abreviatura, tasa, debe, haber in aportes
	]

	periodo(company, anio)
	tabla = tabla_de_ir(company, anio)
	estructura = f"Planilla Nicaragua {anio} - {frappe.get_cached_value('Company', company, 'abbr')}"
	if not frappe.db.exists("Salary Structure", estructura):
		doc = frappe.new_doc("Salary Structure")
		doc.name = estructura
		doc.update({"company": company, "currency": "NIO", "payroll_frequency": "Monthly", "is_active": "Yes"})
		ganancia.update(amount_based_on_formula=1, formula="base")
		doc.append("earnings", ganancia)
		for fila in deducciones:
			doc.append("deductions", fila)
		for fila in patronales:
			doc.append("employer_contributions", fila)
		doc.insert()
		doc.submit()
	return {"estructura": estructura, "tabla": tabla, "cuenta_por_pagar": por_pagar}


def componente(company, nombre, abreviatura, tipo, cuenta_gasto, cuenta_pasivo=None, formula=None, **opciones):
	"""Crea o completa el componente y devuelve su fila para la estructura."""
	if frappe.db.exists("Salary Component", nombre):
		doc = frappe.get_doc("Salary Component", nombre)
	else:
		doc = frappe.new_doc("Salary Component")
		doc.salary_component = nombre
		doc.salary_component_abbr = abreviatura
		doc.type = tipo
		doc.update({"depends_on_payment_days": 0, "is_tax_applicable": 0, **opciones})
	if not any(a.company == company for a in doc.accounts):
		fila = {"company": company, "account": cuenta_gasto}
		if cuenta_pasivo:
			fila["liability_account"] = cuenta_pasivo
		doc.append("accounts", fila)
	doc.save(ignore_permissions=True)
	fila = {"salary_component": nombre, "abbr": doc.salary_component_abbr, **opciones}
	if formula:
		fila.update(amount_based_on_formula=1, formula=formula)
	return fila


def periodo(company, anio):
	inicio, fin = f"{anio}-01-01", f"{anio}-12-31"
	if not frappe.db.exists("Payroll Period", {"company": company, "start_date": inicio}):
		doc = frappe.new_doc("Payroll Period")
		doc.name = f"Planilla {anio} - {frappe.get_cached_value('Company', company, 'abbr')}"
		doc.update({"company": company, "start_date": inicio, "end_date": fin})
		doc.insert()


def tabla_de_ir(company, anio):
	nombre = f"IR Trabajo {anio} - {frappe.get_cached_value('Company', company, 'abbr')}"
	if not frappe.db.exists("Income Tax Slab", nombre):
		doc = frappe.new_doc("Income Tax Slab")
		doc.name = nombre
		# sin "allow_tax_exemption" HRMS no resta el INSS de la renta gravable
		doc.update(
			{"company": company, "currency": "NIO", "effective_from": f"{anio}-01-01", "allow_tax_exemption": 1}
		)
		for desde, hasta, porcentaje in TABLA_IR:
			doc.append("slabs", {"from_amount": desde, "to_amount": hasta, "percent_deduction": porcentaje})
		doc.insert()
		doc.submit()
	return nombre
