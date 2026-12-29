"""Cuentas predeterminadas de una empresa nicaraguense con el catalogo NIIF."""

import frappe

CHART = "Nicaragua - Catálogo de Cuentas"

# campo de Company -> nombre de la cuenta en el catalogo
DEFAULT_ACCOUNTS = {
	"default_cash_account": "Caja General Moneda Nacional",
	"default_bank_account": "Cuenta Corriente Moneda Nacional",
	"default_receivable_account": "Cuentas por Cobrar Moneda Nacional",
	"default_payable_account": "Cuentas por Pagar Moneda Nacional",
	"default_income_account": "Venta de Bienes o Prestación de Servicios Gravados",
	"default_expense_account": "Costo de Bienes",
	"default_inventory_account": "Mercaderías en Almacén",
	"stock_adjustment_account": "Ajuste de Inventarios",
	"stock_received_but_not_billed": "Bienes Adquiridos no Pagados",
	"accumulated_depreciation_account": "Depreciación Acumulada",
	"depreciation_expense_account": "Gasto por Depreciación",
	"capital_work_in_progress_account": "Construcciones en Proceso",
	"asset_received_but_not_billed": "Activos Recibidos no Facturados",
	"round_off_account": "Ajuste por Redondeo",
	"write_off_account": "Castigo de Cuentas",
	"exchange_gain_loss_account": "Diferencial Cambiario",
	"disposal_account": "Ganancia o Pérdida en Venta de Activos",
}


def setup(company=None, patch=True):
	from erpnext.regional.nicaragua import retenciones

	if not company or frappe.db.get_value("Company", company, "chart_of_accounts") != CHART:
		return

	for field, account_name in DEFAULT_ACCOUNTS.items():
		account = frappe.db.get_value(
			"Account", {"company": company, "account_name": account_name, "is_group": 0}
		)
		if account:
			frappe.db.set_value("Company", company, field, account)

	retenciones.configurar(company)
