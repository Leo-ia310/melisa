"""Create explicitly labelled sample transactions in the authorized development company."""
import json
import os
import traceback
from pathlib import Path

import frappe
from frappe.utils import today

BENCH = Path('/workspace/development/frappe-bench')
os.chdir(BENCH)
frappe.init(site='melissa-sqlite.localhost', sites_path=str(BENCH / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
COMPANY = 'MELISA Desarrollo'
NOTE = 'PRUEBA AUTOMATICA MELISA. Datos ficticios de desarrollo, sin validez fiscal.'
results = []
state = {}


def run(label, function):
    frappe.db.savepoint('melisa_test')
    try:
        details = function()
        frappe.db.commit()
        results.append({'test': label, 'passed': True, 'details': details})
    except Exception as exc:
        with (BENCH.parent / 'transaction-traces.log').open('a', encoding='utf-8') as trace:
            trace.write('\nTEST: ' + label + '\n' + traceback.format_exc())
        frappe.db.rollback(save_point='melisa_test')
        results.append({'test': label, 'passed': False, 'error': f'{type(exc).__name__}: {exc}'})


def masters():
    company = frappe.get_doc('Company', COMPANY)
    assert company.default_currency == 'NIO'
    state['company'] = company
    warehouse = frappe.db.get_value('Warehouse', {'company': COMPANY, 'is_group': 0, 'disabled': 0}, 'name')
    assert warehouse
    state['warehouse'] = warehouse
    for doctype, field, name, extra in [
        ('Customer', 'customer_name', 'PRUEBA-MELISA Cliente', {'customer_type': 'Company',
         'customer_group': frappe.db.get_value('Customer Group', {'is_group': 0}, 'name'),
         'territory': frappe.db.get_value('Territory', {'is_group': 0}, 'name')}),
        ('Supplier', 'supplier_name', 'PRUEBA-MELISA Proveedor', {'supplier_type': 'Company',
         'supplier_group': frappe.db.get_value('Supplier Group', {'is_group': 0}, 'name')}),
    ]:
        existing = frappe.db.get_value(doctype, {field: name}, 'name')
        if existing:
            state[doctype] = existing
        else:
            state[doctype] = frappe.get_doc({'doctype': doctype, field: name, **extra}).insert().name
    code = 'PRUEBA-MELISA-001'
    if not frappe.db.exists('Item', code):
        frappe.get_doc({'doctype': 'Item', 'item_code': code, 'item_name': NOTE,
                       'item_group': frappe.db.get_value('Item Group', {'is_group': 0}, 'name'),
                       'stock_uom': 'Nos', 'is_stock_item': 1,
                       'item_defaults': [{'company': COMPANY, 'default_warehouse': warehouse,
                                          'expense_account': company.default_expense_account,
                                          'income_account': company.default_income_account,
                                          'buying_cost_center': company.cost_center,
                                          'selling_cost_center': company.cost_center}]}).insert()
    state['item'] = code
    return {'customer': state['Customer'], 'supplier': state['Supplier'], 'item': code, 'warehouse': warehouse}


def invoice(doctype, party_type, qty, rate):
    assert 'company' in state, 'La preparacion de maestros fallo'
    company = state['company']
    existing = frappe.db.get_value(doctype, {'company': COMPANY, 'remarks': NOTE, 'docstatus': 1}, 'name')
    if existing:
        document = frappe.get_doc(doctype, existing)
    else:
        price_list_type = 'selling' if party_type == 'Customer' else 'buying'
        price_list_field = 'selling_price_list' if party_type == 'Customer' else 'buying_price_list'
        price_list = frappe.db.get_value('Price List', {price_list_type: 1, 'currency': 'NIO', 'enabled': 1}, 'name')
        assert price_list, 'Falta lista de precios habilitada en NIO'
        document = frappe.get_doc({
            'doctype': doctype, 'company': COMPANY, party_type.lower(): state[party_type],
            'posting_date': today(), 'due_date': today(), 'currency': 'NIO', 'conversion_rate': 1,
            price_list_field: price_list, 'price_list_currency': 'NIO', 'plc_conversion_rate': 1,
            'update_stock': 1, 'remarks': NOTE,
            'items': [{'item_code': state['item'], 'qty': qty, 'rate': rate,
                       'warehouse': state['warehouse'], 'cost_center': company.cost_center,
                       'income_account': company.default_income_account,
                       'expense_account': company.default_expense_account}],
        }).insert()
        document.submit()
    assert document.docstatus == 1
    assert float(document.grand_total) == qty * rate
    state[doctype] = document.name
    entries = frappe.get_all('GL Entry', filters={'voucher_type': doctype, 'voucher_no': document.name,
                                                 'is_cancelled': 0}, fields=['debit', 'credit'])
    assert entries and abs(sum(float(e.debit) - float(e.credit) for e in entries)) < 0.01
    return {'document': document.name, 'total_NIO': document.grand_total, 'balanced_GL_entries': len(entries)}


def payments():
    from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry
    cash = frappe.db.get_value('Account', {'company': COMPANY, 'account_type': 'Cash', 'is_group': 0}, 'name')
    assert cash
    paid = []
    for doctype in ('Sales Invoice', 'Purchase Invoice'):
        name = state[doctype]
        outstanding = float(frappe.db.get_value(doctype, name, 'outstanding_amount'))
        if outstanding > 0:
            payment = get_payment_entry(doctype, name, bank_account=cash)
            payment.remarks = NOTE
            payment.insert()
            payment.submit()
            paid.append(payment.name)
        assert abs(float(frappe.db.get_value(doctype, name, 'outstanding_amount'))) < 0.01
    return {'payment_entries': paid, 'receivable_NIO': 0, 'payable_NIO': 0}


def journal():
    cash = frappe.db.get_value('Account', {'company': COMPANY, 'account_type': 'Cash', 'is_group': 0}, 'name')
    equity = frappe.db.get_value('Account', {'company': COMPANY, 'root_type': 'Equity', 'is_group': 0}, 'name')
    assert cash and equity
    existing = frappe.db.get_value('Journal Entry', {'company': COMPANY, 'user_remark': NOTE, 'docstatus': 1}, 'name')
    if not existing:
        entry = frappe.get_doc({'doctype': 'Journal Entry', 'company': COMPANY, 'posting_date': today(),
                                'voucher_type': 'Journal Entry', 'user_remark': NOTE,
                                'accounts': [{'account': cash, 'debit_in_account_currency': 2000},
                                             {'account': equity, 'credit_in_account_currency': 2000}]}).insert()
        entry.submit()
        existing = entry.name
    return {'journal_entry': existing, 'cash_funding_NIO': 2000}


def inventory():
    qty = frappe.db.get_value('Bin', {'item_code': state['item'], 'warehouse': state['warehouse']}, 'actual_qty')
    assert float(qty) == 8, qty
    return {'purchased': 10, 'sold': 2, 'remaining': qty}


def reports():
    from erpnext.accounts.report.general_ledger.general_ledger import execute
    columns, rows, *_ = execute(frappe._dict({'company': COMPANY, 'from_date': today(),
                                             'to_date': today(), 'group_by': 'Group by Voucher (Consolidated)',
                                             'include_dimensions': 0, 'show_opening_entries': 1}))
    assert columns and rows
    return {'report': 'General Ledger', 'columns': len(columns), 'rows': len(rows)}


def employee():
    existing = frappe.db.get_value('Employee', {'first_name': 'PRUEBA-MELISA', 'company': COMPANY}, 'name')
    if not existing:
        gender = frappe.db.get_value('Gender', {}, 'name')
        document = frappe.get_doc({'doctype': 'Employee', 'first_name': 'PRUEBA-MELISA',
                                   'last_name': 'Empleado ficticio', 'company': COMPANY, 'status': 'Active',
                                   'gender': gender, 'date_of_birth': '1990-01-01',
                                   'date_of_joining': today()}).insert()
        existing = document.name
    state['employee'] = existing
    return {'employee': existing, 'fictional': True}


def payroll():
    year = today()[:4]
    holiday_name = f'PRUEBA-MELISA Calendario {year}'
    if not frappe.db.exists('Holiday List', holiday_name):
        calendar = frappe.get_doc({'doctype': 'Holiday List', 'holiday_list_name': holiday_name,
                                  'from_date': f'{year}-01-01', 'to_date': f'{year}-12-31',
                                  'weekly_off': 'Sunday'})
        calendar.get_weekly_off_dates()
        calendar.insert()
    if not frappe.db.exists('Holiday List Assignment', {'applicable_for': 'Company', 'assigned_to': COMPANY,
                                                       'holiday_list': holiday_name, 'docstatus': 1}):
        assignment = frappe.get_doc({'doctype': 'Holiday List Assignment', 'applicable_for': 'Company',
                                     'assigned_to': COMPANY, 'holiday_list': holiday_name,
                                     'from_date': f'{year}-01-01'}).insert()
        assignment.submit()
    component = 'PRUEBA-MELISA Salario base'
    if not frappe.db.exists('Salary Component', component):
        frappe.get_doc({'doctype': 'Salary Component', 'salary_component': component,
                       'salary_component_abbr': 'PML', 'type': 'Earning',
                       'depends_on_payment_days': 0}).insert()
    structure_name = 'PRUEBA-MELISA Mensual'
    if not frappe.db.exists('Salary Structure', structure_name):
        structure = frappe.get_doc({'doctype': 'Salary Structure', 'name': structure_name,
                                    'company': COMPANY, 'currency': 'NIO', 'is_active': 'Yes',
                                    'payroll_frequency': 'Monthly',
                                    'earnings': [{'salary_component': component, 'amount': 10000}]}).insert()
        structure.submit()
    employee_name = state['employee']
    if not frappe.db.exists('Salary Structure Assignment', {'employee': employee_name,
                                                           'salary_structure': structure_name, 'docstatus': 1}):
        assignment = frappe.get_doc({'doctype': 'Salary Structure Assignment', 'employee': employee_name,
                                     'company': COMPANY, 'salary_structure': structure_name,
                                     'from_date': today(), 'base': 10000}).insert()
        assignment.submit()
    existing = frappe.db.get_value('Salary Slip', {'employee': employee_name, 'docstatus': 1}, 'name')
    if existing:
        slip = frappe.get_doc('Salary Slip', existing)
    else:
        from frappe.utils import get_first_day, get_last_day
        slip = frappe.get_doc({'doctype': 'Salary Slip', 'employee': employee_name, 'company': COMPANY,
                              'salary_structure': structure_name, 'posting_date': today(),
                              'start_date': get_first_day(today()), 'end_date': get_last_day(today()),
                              'payroll_frequency': 'Monthly'}).insert()
        slip.submit()
    assert float(slip.gross_pay) == 10000, slip.gross_pay
    return {'salary_slip': slip.name, 'gross_NIO': slip.gross_pay,
            'scope': 'Nomina de ejemplo sin deducciones legales; no es localizacion nicaraguense'}


try:
    run('Clientes, proveedores y articulo', masters)
    run('Compra, inventario y contabilidad', lambda: invoice('Purchase Invoice', 'Supplier', 10, 100))
    run('Venta, facturacion y contabilidad', lambda: invoice('Sales Invoice', 'Customer', 2, 150))
    run('Asiento contable de prueba', journal)
    run('Cuentas por cobrar y pagar', payments)
    run('Existencias', inventory)
    run('Reporte libro mayor', reports)
    run('Recursos humanos', employee)
    run('Nomina de ejemplo', payroll)
finally:
    frappe.destroy()

(BENCH.parent / 'transaction-tests.json').write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding='utf-8')
print(json.dumps(results, indent=2, ensure_ascii=False))
raise SystemExit(0 if all(result['passed'] for result in results) else 1)
