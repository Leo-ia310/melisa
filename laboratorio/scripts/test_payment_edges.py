"""Decimal/partial/cancel checks ONLY in a separately restored test site."""
import json
import os
import traceback
from decimal import Decimal
from pathlib import Path
import frappe
from frappe.utils import today
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry

root = Path('/workspace/development')
bench = root / 'frappe-bench'
site = json.loads((root / 'restore-full-test.json').read_text())['restored_site']
assert site.startswith('melissa-restore-') and site != 'melissa-sqlite.localhost'
os.chdir(bench)
frappe.init(site=site, sites_path=str(bench / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
results = []
company_name = 'MELISA Desarrollo'
note = 'PRUEBA MELISA DECIMALES Y CANCELACION. Datos ficticios sin validez fiscal.'

def money(value):
    return Decimal(str(value)).quantize(Decimal('.01'))

def check_cycle(doctype):
    company = frappe.get_doc('Company', company_name)
    assert company.default_currency == 'NIO'
    item_code = 'PRUEBA-MELISA-SERVICIO-DECIMAL'
    unit_name = 'PRUEBA-MELISA Fraccion'
    if not frappe.db.exists('UOM',unit_name):
        frappe.get_doc({'doctype':'UOM','uom_name':unit_name,'must_be_whole_number':0}).insert()
    if not frappe.db.exists('Item',item_code):
        frappe.get_doc({'doctype':'Item','item_code':item_code,'item_name':item_code,
          'item_group':frappe.db.get_value('Item Group',{'is_group':0},'name'),
          'stock_uom':unit_name,'is_stock_item':0}).insert()
    cash = frappe.db.get_value('Account', {'company':company_name,'account_type':'Cash','is_group':0},'name')
    party = {'customer':'PRUEBA-MELISA Cliente'} if doctype == 'Sales Invoice' else {'supplier':'PRUEBA-MELISA Proveedor'}
    account = company.default_income_account if doctype == 'Sales Invoice' else company.default_expense_account
    account_field = 'income_account' if doctype == 'Sales Invoice' else 'expense_account'
    document = frappe.get_doc({'doctype':doctype, 'company':company_name, **party,
      'posting_date':today(), 'due_date':today(), 'currency':'NIO','conversion_rate':1,
      'disable_rounded_total':1, 'remarks':note, 'items':[
        {'item_code':item_code,'qty':3,'rate':33.33,account_field:account},
        {'item_code':item_code,'qty':0.125,'rate':19.99,account_field:account},
      ]}).insert()
    document.submit()
    frappe.db.commit()
    document.reload()
    assert money(document.grand_total) == Decimal('102.49'), document.grand_total
    assert money(document.outstanding_amount) == Decimal('102.49')
    amounts = []
    for amount in (Decimal('25.25'),Decimal('102.49')):
        payment = get_payment_entry(doctype,document.name,bank_account=cash)
        payment.paid_amount = float(amount)
        payment.received_amount = float(amount)
        payment.references[0].allocated_amount = float(amount)
        payment.remarks = note
        payment.insert()
        payment.submit()
        frappe.db.commit()
        document.reload()
        expected = Decimal('102.49') - amount
        assert money(document.outstanding_amount) == expected, (document.outstanding_amount,expected)
        entries = frappe.get_all('GL Entry',filters={'voucher_type':'Payment Entry','voucher_no':payment.name,'is_cancelled':0},fields=['debit','credit'])
        assert entries and sum(money(row.debit)-money(row.credit) for row in entries) == 0
        payment.cancel()
        frappe.db.commit()
        document.reload()
        assert money(document.outstanding_amount) == Decimal('102.49')
        amounts.append({'payment':payment.name,'paid_NIO':str(amount),'outstanding_before_cancel_NIO':str(expected),'after_cancel_NIO':'102.49'})
    document.cancel()
    frappe.db.commit()
    assert frappe.db.get_value(doctype,document.name,'docstatus') == 2
    assert frappe.db.count('GL Entry',{'voucher_type':doctype,'voucher_no':document.name,'is_cancelled':0}) == 0
    return {'invoice':document.name,'total_NIO':'102.49','cycles':amounts,'invoice_cancelled':True}

try:
    for doctype in ('Sales Invoice','Purchase Invoice'):
        try:
            results.append({'test':doctype+' decimal/partial/full/cancel','passed':True,'details':check_cycle(doctype)})
        except Exception as error:
            frappe.db.rollback()
            results.append({'test':doctype+' decimal/partial/full/cancel','passed':False,'error':str(error),'trace':traceback.format_exc()})
finally:
    frappe.destroy()
result = {'site':site,'tests':results,'source_site_untouched':True}
(root / 'payment-edge-tests.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
raise SystemExit(0 if all(row['passed'] for row in results) else 1)
