"""Ajustes de cierre de la NIIF para las PYMES.

Cada ajuste se calcula a partir de datos del sistema y de supuestos que escribe
el usuario (tasas, valores), y produce un asiento en borrador para revisión.
"""

import frappe
from frappe.utils import cint, flt, getdate

TRAMOS = [
	("range0", "No vencida"),
	("range1", "Vencida 1 a 30 días"),
	("range2", "Vencida 31 a 60 días"),
	("range3", "Vencida 61 a 90 días"),
	("range4", "Vencida más de 90 días"),
]

CUENTAS_SUGERIDAS = {
	"incobrables": {"gasto": "Cuentas Incobrables", "estimacion": "Estimación para Cuentas Incobrables"},
	"inventario": {"gasto": "Pérdida por Deterioro de Inventarios", "estimacion": "Estimación por Deterioro de Inventarios"},
	"provision": {"gasto": "Gasto por Provisiones"},
	"diferido": {
		"activo": "Activo por Impuestos Diferidos",
		"pasivo": "Pasivo por Impuestos Diferidos",
		"gasto": "Impuesto a las Ganancias Diferido",
	},
	"arrendamiento": {
		"activo": "Equipos y Maquinaria en Arrendamiento",
		"pasivo": "Obligaciones por Arrendamiento Financiero a Largo Plazo",
	},
}


# --- Cálculos sin base de datos ---


def estimacion_por_antiguedad(saldos, tasas):
	"""[(tramo, saldo, tasa %, estimado)] y total estimado."""
	filas = [(nombre, flt(saldo), flt(tasas.get(clave)), flt(flt(saldo) * flt(tasas.get(clave)) / 100, 2))
		for clave, nombre, saldo in saldos]
	return filas, flt(sum(f[3] for f in filas), 2)


def perdida_por_valor_neto(cantidad, costo, precio, gastos_venta):
	"""Sección 13: el inventario se mide al menor entre costo y precio de venta menos gastos de venta."""
	neto = flt(precio) * (1 - flt(gastos_venta) / 100)
	return flt(max(0, flt(costo) - neto) * flt(cantidad), 2)


def impuesto_diferido(partidas, tasa):
	"""(activo, pasivo) por diferencias temporarias. `tipo` es "Activo" o "Pasivo"."""
	activo = pasivo = 0.0
	for p in partidas:
		diferencia = flt(p.get("importe_libros")) - flt(p.get("base_fiscal"))
		if p.get("tipo") == "Pasivo":
			diferencia = -diferencia
		# positiva: se pagará impuesto en el futuro; negativa: se recuperará
		if diferencia > 0:
			pasivo += diferencia
		else:
			activo -= diferencia
	return flt(activo * flt(tasa) / 100, 2), flt(pasivo * flt(tasa) / 100, 2)


def tabla_de_arrendamiento(cuota, numero, tasa_anual, por_anio=12, anticipada=False):
	"""Valor presente de los pagos y tabla de amortización (sección 20)."""
	cuota, numero, por_anio = flt(cuota), cint(numero), cint(por_anio) or 12
	if cuota <= 0 or numero <= 0 or numero > 600:
		frappe.throw("Indique una cuota positiva y entre 1 y 600 pagos.")
	i = flt(tasa_anual) / 100 / por_anio
	valor = cuota * numero if not i else cuota * (1 - (1 + i) ** -numero) / i
	if anticipada:
		valor *= 1 + i
	saldo, filas = valor, []
	for n in range(1, numero + 1):
		interes = 0 if anticipada and n == 1 else saldo * i
		abono = saldo if n == numero else cuota - interes
		saldo -= abono
		filas.append((n, flt(abono + interes, 2), flt(interes, 2), flt(abono, 2), flt(saldo, 2)))
	return flt(valor, 2), filas


# --- Datos del sistema ---


def saldo_cuenta(cuenta, fecha):
	"""Débito menos crédito acumulado hasta la fecha."""
	return flt(
		sum(
			flt(r.debit) - flt(r.credit)
			for r in frappe.get_all(
				"GL Entry",
				filters={"account": cuenta, "is_cancelled": 0, "posting_date": ["<=", getdate(fecha)]},
				fields=["debit", "credit"],
			)
		),
		2,
	)


def cartera_por_antiguedad(company, fecha):
	from erpnext.accounts.report.accounts_receivable.accounts_receivable import execute

	datos = execute(
		frappe._dict(
			company=company,
			report_date=fecha,
			ageing_based_on="Due Date",
			calculate_ageing_with="Report Date",
			range="30, 60, 90",
			party_type="Customer",
		)
	)[1]
	totales = {clave: 0.0 for clave, _ in TRAMOS}
	for fila in datos:
		if fila.get("voucher_no"):
			for clave, _ in TRAMOS:
				totales[clave] += flt(fila.get(clave))
	return [(clave, nombre, totales[clave]) for clave, nombre in TRAMOS]


def inventario_con_precio(company):
	"""[(artículo, cantidad, costo unitario, precio de venta o None)] con existencia."""
	bodegas = frappe.get_all("Warehouse", filters={"company": company}, pluck="name")
	moneda = frappe.get_cached_value("Company", company, "default_currency")
	existencias = {}
	for b in frappe.get_all(
		"Bin",
		filters={"warehouse": ["in", bodegas or [""]], "actual_qty": [">", 0]},
		fields=["item_code", "actual_qty", "stock_value"],
	):
		cantidad, valor = existencias.get(b.item_code, (0, 0))
		existencias[b.item_code] = (cantidad + flt(b.actual_qty), valor + flt(b.stock_value))
	precios = {
		p.item_code: flt(p.price_list_rate)
		for p in frappe.get_all(
			"Item Price",
			filters={"item_code": ["in", list(existencias) or [""]], "selling": 1, "currency": moneda},
			fields=["item_code", "price_list_rate"],
			order_by="valid_from asc",
		)
	}
	return [(item, cant, valor / cant, precios.get(item)) for item, (cant, valor) in sorted(existencias.items())]


# --- Ajustes ---


def linea(cuenta, debe=0, haber=0):
	return {"account": cuenta, "debit_in_account_currency": flt(debe, 2), "credit_in_account_currency": flt(haber, 2)}


def par(cargo, abono, monto):
	"""Cargo/abono por `monto`; si es negativo se invierte (reversión)."""
	if not flt(monto, 2):
		return []
	if monto < 0:
		cargo, abono, monto = abono, cargo, -monto
	return [linea(cargo, debe=monto), linea(abono, haber=monto)]


def ajuste_incobrables(company, fecha, d):
	filas, estimado = estimacion_por_antiguedad(cartera_por_antiguedad(company, fecha), d)
	actual = -saldo_cuenta(d.estimacion, fecha)
	ajuste = flt(estimado - actual, 2)
	return {
		"columnas": ["Antigüedad", "Saldo", "Tasa %", "Estimado"],
		"filas": filas,
		"resumen": [["Estimación requerida", estimado], ["Saldo actual", actual], ["Ajuste", ajuste]],
		"asiento": par(d.gasto, d.estimacion, ajuste),
	}


def ajuste_inventario(company, fecha, d):
	filas, sin_precio, requerido = [], [], 0.0
	for item, cantidad, costo, precio in inventario_con_precio(company):
		if precio is None:
			sin_precio.append(item)
			continue
		perdida = perdida_por_valor_neto(cantidad, costo, precio, d.gastos_venta)
		if perdida:
			filas.append((item, cantidad, flt(costo, 2), precio, perdida))
			requerido += perdida
	actual = -saldo_cuenta(d.estimacion, fecha)
	ajuste = flt(requerido - actual, 2)
	return {
		"columnas": ["Producto", "Existencia", "Costo", "Precio venta", "Pérdida"],
		"filas": filas,
		"resumen": [["Estimación requerida", requerido], ["Saldo actual", actual], ["Ajuste", ajuste]],
		"avisos": (
			[f"Sin precio de venta, no evaluados: {', '.join(sin_precio[:20])} ({len(sin_precio)})"]
			if sin_precio
			else []
		)
		+ ["Usa la existencia y el precio actuales, no los de la fecha indicada."],
		"asiento": par(d.gasto, d.estimacion, ajuste),
	}


def ajuste_provision(company, fecha, d):
	monto = flt(d.monto, 2)
	if monto <= 0:
		frappe.throw("Indique la mejor estimación de la obligación.")
	return {"resumen": [["Provisión", monto]], "asiento": par(d.gasto, d.pasivo, monto)}


def ajuste_diferido(company, fecha, d):
	partidas = frappe.parse_json(d.partidas or "[]")
	if not partidas:
		frappe.throw("Agregue al menos una diferencia temporaria.")
	activo, pasivo = impuesto_diferido(partidas, d.tasa)
	activo_actual, pasivo_actual = saldo_cuenta(d.activo, fecha), -saldo_cuenta(d.pasivo, fecha)
	cambio_activo, cambio_pasivo = flt(activo - activo_actual, 2), flt(pasivo - pasivo_actual, 2)
	lineas = []
	if cambio_activo:
		lineas += par(d.activo, d.gasto, cambio_activo)
	if cambio_pasivo:
		lineas += par(d.gasto, d.pasivo, cambio_pasivo)
	return {
		"resumen": [
			["Activo diferido requerido", activo],
			["Activo actual", activo_actual],
			["Pasivo diferido requerido", pasivo],
			["Pasivo actual", pasivo_actual],
		],
		"asiento": lineas,
	}


def ajuste_arrendamiento(company, fecha, d):
	valor, filas = tabla_de_arrendamiento(d.cuota, d.numero, d.tasa, d.por_anio, cint(d.anticipada))
	return {
		"columnas": ["N.º", "Cuota", "Interés", "Abono", "Saldo"],
		"filas": filas,
		"resumen": [["Valor presente de los pagos", valor]],
		"avisos": [
			"Solo para arrendamientos financieros. Si el valor razonable del bien es menor, use ese importe."
		],
		"asiento": par(d.activo, d.pasivo, valor),
	}


AJUSTES = {
	"incobrables": (ajuste_incobrables, "Estimación de cuentas incobrables (NIIF PYMES, sección 11)"),
	"inventario": (ajuste_inventario, "Inventario a valor neto realizable (NIIF PYMES, secciones 13 y 27)"),
	"provision": (ajuste_provision, "Provisión (NIIF PYMES, sección 21)"),
	"diferido": (ajuste_diferido, "Impuesto diferido (NIIF PYMES, sección 29)"),
	"arrendamiento": (ajuste_arrendamiento, "Arrendamiento financiero (NIIF PYMES, sección 20)"),
}


def preparar(tipo, company, fecha, datos):
	if tipo not in AJUSTES:
		frappe.throw("Ajuste desconocido")
	frappe.has_permission("Journal Entry", "create", throw=True)
	frappe.has_permission("Company", "read", company, throw=True)
	d = frappe._dict(frappe.parse_json(datos))
	necesarias = {"gasto", "estimacion"} if tipo in ("incobrables", "inventario") else set(CUENTAS_SUGERIDAS[tipo])
	if tipo == "provision":
		necesarias.add("pasivo")
	if any(not d.get(campo) for campo in necesarias):
		frappe.throw("Seleccione todas las cuentas del ajuste.")
	for campo in ("gasto", "estimacion", "activo", "pasivo"):
		if d.get(campo) and frappe.db.get_value("Account", d[campo], "company") != company:
			frappe.throw(f"La cuenta {frappe.utils.escape_html(d[campo])} no pertenece a la empresa.")
	return AJUSTES[tipo][0](company, getdate(fecha), d), d


@frappe.whitelist()
def cuentas_sugeridas(tipo: str, company: str):
	frappe.has_permission("Company", "read", company, throw=True)
	return {
		campo: frappe.db.get_value("Account", {"company": company, "account_name": nombre, "is_group": 0})
		for campo, nombre in CUENTAS_SUGERIDAS.get(tipo, {}).items()
	}


@frappe.whitelist()
def calcular(tipo: str, company: str, fecha: str, datos: str):
	return preparar(tipo, company, fecha, datos)[0]


@frappe.whitelist(methods=["POST"])
def crear_asiento(tipo: str, company: str, fecha: str, datos: str):
	resultado, d = preparar(tipo, company, fecha, datos)
	if not resultado["asiento"]:
		frappe.throw("No hay ajuste que registrar: el saldo ya es el requerido.")
	concepto = AJUSTES[tipo][1]
	if d.concepto:
		concepto += f": {d.concepto}"
	asiento = frappe.get_doc(
		{
			"doctype": "Journal Entry",
			"voucher_type": "Journal Entry",
			"company": company,
			"posting_date": fecha,
			"user_remark": concepto,
			"accounts": resultado["asiento"],
		}
	).insert()
	return asiento.name
