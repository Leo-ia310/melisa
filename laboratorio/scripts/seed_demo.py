"""Idempotent fictional dataset, ONLY for MELISA Desarrollo on Desktop SQLite.

Uses normal document insertion/submission, validations, stock and GL posting.
Never writes accounting/stock ledgers directly or suppresses business rules.
"""
import json
import os
import time
import traceback
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

import frappe
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry

ROOT = Path('/workspace/development')
os.chdir(ROOT / 'frappe-bench')
frappe.init(site='melissa-sqlite.localhost', sites_path='sites')
frappe.connect()
frappe.set_user('Administrator')
assert frappe.conf.db_type == 'sqlite'
COMPANY = 'MELISA Desarrollo'
assert frappe.db.exists('Company', COMPANY)
company = frappe.get_doc('Company', COMPANY)
assert company.default_currency == 'NIO'
NOTE = 'DEMO MELISA 2026 — DATOS FICTICIOS SIN VALIDEZ FISCAL'
receipt_path = ROOT / 'demo-dataset.json'
enriched_path = ROOT / 'enriched-dataset.json'
if enriched_path.exists() and json.loads(enriched_path.read_text()).get('renames'):
    print('El conjunto ya usa nombres naturales. No se recrean los antiguos maestros DEMO; usar Ampliar-Datos.ps1.')
    frappe.destroy()
    raise SystemExit(0)
receipt = json.loads(receipt_path.read_text()) if receipt_path.exists() else {'dataset': NOTE, 'documents': {}, 'masters': {}}
started = time.monotonic()


def checkpoint():
    receipt['elapsed_seconds_this_run'] = round(time.monotonic()-started, 1)
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2, default=str))


def ensure(doctype, filters, values):
    name = frappe.db.get_value(doctype, filters, 'name')
    if name:
        return name
    doc = frappe.get_doc({'doctype': doctype, **values}).insert()
    frappe.db.commit()
    return doc.name


def document(key, doctype, values, submit=False):
    if key in receipt['documents']:
        name = receipt['documents'][key]['name']
        assert frappe.db.exists(doctype, name), 'Falta un documento del manifiesto; revisar antes de continuar'
        return name
    # CLI transactions need the same early writer reservation used by POST.
    # Do not upgrade a long-lived read snapshot while web/worker are writing.
    frappe.db.commit()
    # commit() opens an empty deferred transaction; settle it before reserving
    # the writer. This commits, rather than discarding, any after-commit work.
    frappe.db._conn.commit()
    frappe.db.sql('BEGIN IMMEDIATE')
    tag = f'{NOTE} | {key}'
    # Also recover safely if the last commit succeeded but receipt writing failed.
    name = frappe.db.get_value(doctype, {'company': COMPANY, 'remarks': tag}, 'name')
    if not name:
        doc = frappe.get_doc({'doctype': doctype, 'company': COMPANY, **values, 'remarks': tag}).insert()
        if submit:
            doc.submit()
        name = doc.name
        frappe.db.commit()
    receipt['documents'][key] = {'doctype': doctype, 'name': name, 'submitted': submit}
    if len(receipt['documents']) % 10 == 0:
        checkpoint()
        print(json.dumps({'documents': len(receipt['documents']), 'last': key, 'seconds': round(time.monotonic()-started)}, ensure_ascii=False), flush=True)
    return name


try:
    if not frappe.db.exists('Fiscal Year','2026'):
        frappe.get_doc({'doctype':'Fiscal Year','year':'2026','year_start_date':'2026-01-01','year_end_date':'2026-12-31','companies':[{'company':COMPANY}]}).insert()
        frappe.db.commit()
    warehouse = frappe.db.get_value('Warehouse', {'company': COMPANY, 'is_group': 0, 'disabled': 0}, 'name')
    cash = frappe.db.get_value('Account', {'company': COMPANY, 'account_type': 'Cash', 'is_group': 0}, 'name')
    assert warehouse and cash and company.default_income_account and company.default_expense_account
    uom = ensure('UOM', {'name': 'Unidad'}, {'uom_name': 'Unidad', 'must_be_whole_number': 1})
    customer_group = ensure('Customer Group', {'name': 'Clientes de demostración'}, {'customer_group_name': 'Clientes de demostración', 'parent_customer_group': frappe.db.get_value('Customer Group', {'is_group': 1}, 'name')})
    supplier_group = ensure('Supplier Group', {'name': 'Proveedores de demostración'}, {'supplier_group_name': 'Proveedores de demostración', 'parent_supplier_group': frappe.db.get_value('Supplier Group', {'is_group': 1}, 'name')})
    territory = frappe.db.get_value('Territory', {'is_group': 0}, 'name')
    selling = ensure('Price List', {'name': 'Venta demostración NIO'}, {'price_list_name': 'Venta demostración NIO', 'selling': 1, 'currency': 'NIO', 'enabled': 1})
    buying = ensure('Price List', {'name': 'Compra demostración NIO'}, {'price_list_name': 'Compra demostración NIO', 'buying': 1, 'currency': 'NIO', 'enabled': 1})
    customers, suppliers, items = [], [], []
    for i in range(200):
        name = f'DEMO MELISA Cliente {i+1:03d} — Comercio ficticio'
        customers.append(ensure('Customer', {'customer_name': name}, {'customer_name': name, 'customer_type': 'Company', 'customer_group': customer_group, 'territory': territory, 'default_currency': 'NIO', 'email_id': f'cliente{i+1:03d}@melisa.example'}))
    for i in range(40):
        name = f'DEMO MELISA Proveedor {i+1:03d} — Distribuidora ficticia'
        suppliers.append(ensure('Supplier', {'supplier_name': name}, {'supplier_name': name, 'supplier_type': 'Company', 'supplier_group': supplier_group, 'country': 'Nicaragua', 'default_currency': 'NIO', 'email_id': f'proveedor{i+1:03d}@melisa.example'}))
    categories = [
        ('Abarrotes', ['Arroz', 'Frijoles', 'Azúcar', 'Aceite', 'Pasta']),
        ('Bebidas', ['Café', 'Té', 'Agua', 'Jugo', 'Cacao']),
        ('Limpieza', ['Jabón', 'Detergente', 'Desinfectante', 'Esponja', 'Escoba']),
        ('Papelería', ['Cuaderno', 'Lápiz', 'Bolígrafo', 'Carpeta', 'Papel']),
        ('Ferretería', ['Tornillos', 'Clavos', 'Cinta', 'Brocha', 'Llave']),
        ('Hogar', ['Vaso', 'Plato', 'Taza', 'Recipiente', 'Toalla']),
        ('Cuidado personal', ['Champú', 'Pasta dental', 'Cepillo', 'Crema', 'Peine']),
        ('Accesorios', ['Cable', 'Adaptador', 'Funda', 'Soporte', 'Organizador']),
        ('Empaques', ['Bolsa', 'Caja', 'Rollo', 'Sobre', 'Envase']),
        ('Alimentos', ['Galletas', 'Avena', 'Harina', 'Sal', 'Cereal']),
    ]
    root_group = frappe.db.get_value('Item Group', {'is_group': 1}, 'name')
    for i in range(300):
        category, names = categories[i//30]
        group = ensure('Item Group', {'name': f'DEMO {category}'}, {'item_group_name': f'DEMO {category}', 'parent_item_group': root_group})
        code = f'DEMO-MELISA-{i+1:04d}'
        name = f'{names[i%5]} presentación {i%6+1} — DEMO {i+1:03d}'
        cost = round(12.5 + (i%47)*7.25, 2)
        price = round(cost * 1.35, 2)
        ensure('Item', {'name': code}, {'item_code': code, 'item_name': name, 'description': f'{NOTE}. Producto de ejemplo de {category.lower()}.', 'item_group': group, 'stock_uom': uom, 'is_stock_item': 1, 'item_defaults': [{'company': COMPANY, 'default_warehouse': warehouse, 'income_account': company.default_income_account, 'expense_account': company.default_expense_account, 'buying_cost_center': company.cost_center, 'selling_cost_center': company.cost_center}]})
        for price_list, amount in [(selling, price), (buying, cost)]:
            ensure('Item Price', {'item_code': code, 'price_list': price_list}, {'item_code': code, 'price_list': price_list, 'currency': 'NIO', 'price_list_rate': amount, 'uom': uom})
        items.append({'item_code': code, 'cost': cost, 'price': price})
    receipt['masters'] = {'customers': len(customers), 'suppliers': len(suppliers), 'items': len(items), 'price_lists': [selling, buying]}
    checkpoint()
    print(json.dumps({'masters': receipt['masters']}, ensure_ascii=False), flush=True)

    def lines(indices, qty, sale):
        return [{'item_code': items[n%300]['item_code'], 'qty': qty, 'rate': items[n%300]['price' if sale else 'cost'], 'warehouse': warehouse, 'cost_center': company.cost_center, 'income_account': company.default_income_account, 'expense_account': company.default_expense_account} for n in indices]

    def invoice_values(sale, i, draft=False):
        when = date(2026, 2, 1) + timedelta(days=(i*320)//250) if sale else date(2026, 1, 1) + timedelta(days=i//10)
        return {('customer' if sale else 'supplier'): (customers[i%200] if sale else suppliers[i%40]), 'posting_date': str(when), 'due_date': str(when + timedelta(days=30)), 'set_posting_time': 1, 'currency': 'NIO', 'conversion_rate': 1, 'disable_rounded_total': 1, ('selling_price_list' if sale else 'buying_price_list'): selling if sale else buying, 'price_list_currency': 'NIO', 'plc_conversion_rate': 1, 'update_stock': 0 if draft else 1, 'items': lines([i*3, i*3+1, i*3+2] if sale else [i*2,i*2+1], 1+i%3 if sale else 100, sale)}

    # All purchases precede sales; preserve real stock valuation and chronology.
    for i in range(150):
        document(f'compra-{i+1:04d}', 'Purchase Invoice', invoice_values(False, i), True)
    for i in range(250):
        document(f'venta-{i+1:04d}', 'Sales Invoice', invoice_values(True, i), True)
    for i in range(200):
        key = f'pago-{i+1:04d}'
        if key in receipt['documents']:
            continue
        sale = i < 150
        source = receipt['documents'][f'{"venta" if sale else "compra"}-{i+1 if sale else i-149:04d}']
        bill = frappe.get_doc(source['doctype'], source['name'])
        amount = float(bill.outstanding_amount)
        if 100 <= i < 150:
            amount = float((Decimal(str(amount))/2).quantize(Decimal('.01')))
        entry = get_payment_entry(source['doctype'], bill.name, party_amount=amount, bank_account=cash)
        entry.posting_date = bill.posting_date
        entry.reference_date = bill.posting_date
        # Standard factory supplies accounts, exchange rates and allocations.
        values = entry.as_dict()
        for field in ('doctype', 'name', '__islocal', 'docstatus'):
            values.pop(field, None)
        document(key, 'Payment Entry', values, True)
    for i in range(200):
        when = date(2026, 4, 1) + timedelta(days=i)
        document(f'cotizacion-{i+1:04d}', 'Quotation', {'quotation_to': 'Customer', 'party_name': customers[i%200], 'transaction_date': str(when), 'valid_till': str(when+timedelta(days=30)), 'order_type': 'Sales', 'currency': 'NIO', 'selling_price_list': selling, 'items': lines([i,i+10], 2, True)}, i%4 == 0)
    for i in range(100):
        when = date(2026, 6, 1) + timedelta(days=i)
        document(f'orden-compra-{i+1:04d}', 'Purchase Order', {'supplier': suppliers[i%40], 'transaction_date': str(when), 'schedule_date': str(when+timedelta(days=7)), 'currency': 'NIO', 'buying_price_list': buying, 'items': [{**row, 'schedule_date': str(when+timedelta(days=7))} for row in lines([i,i+20], 10, False)]})
    for i in range(100):
        document(f'venta-borrador-{i+1:04d}', 'Sales Invoice', invoice_values(True, i, True))

    # A working fictional till allows the POS to show products immediately.
    mode = ensure('Mode of Payment', {'name': 'Efectivo DEMO'}, {'mode_of_payment': 'Efectivo DEMO', 'type': 'Cash', 'accounts': [{'company': COMPANY, 'default_account': cash}]})
    bank_parent = frappe.db.get_value('Account', {'company': COMPANY, 'is_group': 1, 'account_type': 'Bank'}, 'name')
    if not bank_parent:
        bank_parent = frappe.db.get_value('Account', {'company': COMPANY, 'is_group': 1, 'account_name': 'Bank Accounts'}, 'name')
    assert bank_parent
    bank = ensure('Account', {'company': COMPANY, 'account_name': 'Banco de demostración'}, {'company': COMPANY, 'account_name': 'Banco de demostración', 'account_type': 'Bank', 'parent_account': bank_parent, 'account_currency': 'NIO'})
    if not company.default_bank_account:
        company.default_bank_account = bank
        company.save()
        frappe.db.commit()
    receipt['demo_bank_account'] = bank
    profile = ensure('POS Profile', {'name': 'MELISA Caja DEMO'}, {'name': 'MELISA Caja DEMO', 'company': COMPANY, 'customer': customers[0], 'currency': 'NIO', 'warehouse': warehouse, 'selling_price_list': selling, 'write_off_account': company.default_expense_account, 'write_off_cost_center': company.cost_center, 'write_off_limit': 1, 'income_account': company.default_income_account, 'expense_account': company.default_expense_account, 'cost_center': company.cost_center, 'disable_rounded_total': 1, 'hide_images': 1, 'update_stock': 1, 'payments': [{'mode_of_payment': mode, 'default': 1}], 'applicable_for_users': [{'user': 'Administrator', 'default': 1}]})
    if not frappe.db.exists('POS Opening Entry', {'company': COMPANY, 'user': 'Administrator', 'docstatus': 1, 'status': 'Open'}):
        opening = frappe.get_doc({'doctype': 'POS Opening Entry', 'company': COMPANY, 'pos_profile': profile, 'user': 'Administrator', 'period_start_date': frappe.utils.now_datetime(), 'balance_details': [{'mode_of_payment': mode, 'opening_amount': 1000}]}).insert()
        opening.submit()
        frappe.db.commit()
    receipt['pos_profile'] = profile
    receipt['completed'] = len(receipt['documents']) == 1000
    checkpoint()
    print(json.dumps({'completed': receipt['completed'], 'documents': len(receipt['documents']), 'masters': receipt['masters'], 'pos_profile': profile}, ensure_ascii=False), flush=True)
except Exception:
    frappe.db.rollback()
    receipt['completed'] = False
    checkpoint()
    with (ROOT / 'demo-dataset-trace.log').open('a') as trace:
        trace.write(traceback.format_exc())
    raise
finally:
    frappe.destroy()
