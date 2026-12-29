"""Read-only reconciliation of the fictional dataset and its posted ledgers."""
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path
import frappe

frappe.init(site='melissa-sqlite.localhost', sites_path='sites')
frappe.connect()
frappe.set_user('Administrator')
root = Path('/workspace/development')
data = json.loads((root/'demo-dataset.json').read_text())
assert data['completed'] and len(data['documents']) == 1000
counts = Counter()
for record in data['documents'].values():
    doc = frappe.db.get_value(record['doctype'], record['name'], ['docstatus', 'company'], as_dict=True)
    assert doc and doc.company == 'MELISA Desarrollo'
    assert doc.docstatus == (1 if record['submitted'] else 0)
    counts[record['doctype']] += 1
expected = {f'DEMO-MELISA-{i+1:04d}': Decimal(100) for i in range(300)}
for i in range(250):
    for j in range(3):
        expected[f'DEMO-MELISA-{(i*3+j)%300+1:04d}'] -= Decimal(1+i%3)
enriched=root/'enriched-dataset.json'
aliases=json.loads(enriched.read_text()).get('renames',{}) if enriched.exists() else {}
for code, qty in expected.items():
    code=aliases.get(f'Item:{code}',code)
    actual = sum(Decimal(str(r.actual_qty)) for r in frappe.get_all('Bin', filters={'item_code': code}, fields=['actual_qty']))
    assert actual == qty, (code, actual, qty)
for i in range(250):
    name = data['documents'][f'venta-{i+1:04d}']['name']
    doc = frappe.db.get_value('Sales Invoice', name, ['grand_total','outstanding_amount'], as_dict=True)
    total, outstanding = Decimal(str(doc.grand_total)), Decimal(str(doc.outstanding_amount))
    expected_due = Decimal(0) if i < 100 else total - (total/2).quantize(Decimal('.01')) if i < 150 else total
    assert abs(outstanding-expected_due) < Decimal('.011'), (name, outstanding, expected_due)
for i in range(150):
    name = data['documents'][f'compra-{i+1:04d}']['name']
    doc = frappe.db.get_value('Purchase Invoice', name, ['grand_total','outstanding_amount'], as_dict=True)
    assert abs(Decimal(str(doc.outstanding_amount)) - (Decimal(0) if i < 50 else Decimal(str(doc.grand_total)))) < Decimal('.011')
bad = frappe.db.sql('''SELECT voucher_type, voucher_no, SUM(debit-credit) AS difference
    FROM `tabGL Entry` WHERE company=%s AND is_cancelled=0
    GROUP BY voucher_type, voucher_no HAVING ABS(SUM(debit-credit)) > 0.005''', ('MELISA Desarrollo',))
assert not bad, bad
assert frappe.db.sql('PRAGMA integrity_check')[0][0] == 'ok'
result = {'passed': True, 'documents': len(data['documents']), 'counts': dict(counts), 'masters': data['masters'],
          'stock_items_checked': len(expected), 'demo_stock_units': str(sum(expected.values())),
          'sales_balances_checked': 250, 'purchase_balances_checked': 150,
          'unbalanced_vouchers': len(bad), 'sqlite_integrity': 'ok', 'fictional': True}
(root/'demo-verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
print(json.dumps(result, ensure_ascii=False, indent=2))
frappe.destroy()
