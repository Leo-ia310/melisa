"""Libro de ventas o de compras con RUC, base e IVA de cada documento contabilizado."""

import frappe
from frappe.utils import flt, getdate


def execute(filters=None):
	f = frappe._dict(filters or {})
	compras = f.tipo == "Compras"
	doctype, parte = ("Purchase Invoice", "supplier") if compras else ("Sales Invoice", "customer")
	frappe.has_permission(doctype, "read", throw=True)
	frappe.has_permission("Company", "read", doc=f.company, throw=True)

	campos = ["name", "posting_date", parte, f"{parte}_name", "tax_id", "base_net_total"]
	if compras:
		campos.append("bill_no")
	documentos = frappe.get_list(
		doctype,
		filters=[
			["company", "=", f.company],
			["docstatus", "=", 1],
			["posting_date", "between", [getdate(f.from_date), getdate(f.to_date)]],
		],
		fields=campos,
		order_by="posting_date asc, name asc",
		limit_page_length=0,
	)
	tabla = "Purchase Taxes and Charges" if compras else "Sales Taxes and Charges"
	iva = {}
	for t in frappe.get_all(
		tabla,
		filters={"parenttype": doctype, "parent": ["in", [d.name for d in documentos] or [""]]},
		fields=["parent", "account_head", "base_tax_amount_after_discount_amount"],
	):
		if "IVA" in t.account_head or "Valor Agregado" in t.account_head:
			iva[t.parent] = iva.get(t.parent, 0) + flt(t.base_tax_amount_after_discount_amount)

	filas = [
		{
			"fecha": d.posting_date,
			"documento": d.name,
			"factura": d.get("bill_no") if compras else d.name,
			"ruc": d.tax_id,
			"nombre": d.get(f"{parte}_name"),
			"base": flt(d.base_net_total, 2),
			"iva": flt(iva.get(d.name), 2),
			# las retenciones no reducen el valor de la factura
			"total": flt(flt(d.base_net_total) + flt(iva.get(d.name)), 2),
		}
		for d in documentos
	]
	moneda = frappe.get_cached_value("Company", f.company, "default_currency")
	dinero = lambda campo, texto: {"fieldname": campo, "label": texto, "fieldtype": "Currency", "options": moneda, "width": 140}
	columnas = [
		{"fieldname": "fecha", "label": "Fecha", "fieldtype": "Date", "width": 100},
		{"fieldname": "documento", "label": "Documento", "fieldtype": "Link", "options": doctype, "width": 170},
		{"fieldname": "factura", "label": "N.º de factura", "fieldtype": "Data", "width": 150},
		{"fieldname": "ruc", "label": "RUC / Cédula", "fieldtype": "Data", "width": 150},
		{"fieldname": "nombre", "label": "Proveedor" if compras else "Cliente", "fieldtype": "Data", "width": 220},
		dinero("base", "Base"),
		dinero("iva", "IVA"),
		dinero("total", "Total"),
	]
	if filas:
		filas.append({"nombre": "Total", **{k: flt(sum(x[k] for x in filas), 2) for k in ("base", "iva", "total")}, "bold": 1})
	return columnas, filas
