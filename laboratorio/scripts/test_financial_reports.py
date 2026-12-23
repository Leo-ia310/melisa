import json
import os
import traceback
from pathlib import Path
import frappe
from frappe.utils import today

root=Path('/workspace/development')
bench=root/'frappe-bench'
os.chdir(bench)
frappe.init(site='melissa-sqlite.localhost',sites_path=str(bench/'sites'))
frappe.connect()
frappe.set_user('Administrator')
results=[]
try:
    year=frappe.db.get_value('Fiscal Year',{'disabled':0},'name')
    filters=frappe._dict({'company':'MELISA Desarrollo','filter_based_on':'Fiscal Year',
      'from_fiscal_year':year,'to_fiscal_year':year,'periodicity':'Yearly',
      'include_default_book_entries':1,'presentation_currency':'NIO',
      'report_date':today(),'ageing_based_on':'Due Date','range':'30,60,90,120'})
    filters.from_date=str(frappe.db.get_value('Fiscal Year',year,'year_start_date'))
    filters.to_date=today()
    reports={
      'Profit and Loss Statement':'erpnext.accounts.report.profit_and_loss_statement.profit_and_loss_statement',
      'Balance Sheet':'erpnext.accounts.report.balance_sheet.balance_sheet',
      'Accounts Receivable':'erpnext.accounts.report.accounts_receivable.accounts_receivable',
      'Accounts Payable':'erpnext.accounts.report.accounts_payable.accounts_payable',
      'Stock Balance':'erpnext.stock.report.stock_balance.stock_balance',
    }
    import importlib
    for name,module in reports.items():
        try:
            result=importlib.import_module(module).execute(filters.copy())
            columns,rows,*rest=result
            assert columns is not None and rows is not None
            summary=result[4] if len(result)>4 else None
            if name == 'Profit and Loss Statement':
                assert [row['value'] for row in summary] == [300,200,100],summary
            elif name == 'Balance Sheet':
                values=[row['value'] for row in summary]
                assert values == [2100,0,2000,100],values
                assert values[0] == sum(values[1:])
            elif name in ('Accounts Receivable','Accounts Payable'):
                assert not rows,rows
            elif name == 'Stock Balance':
                item=next(row for row in rows if row.get('item_code') == 'PRUEBA-MELISA-001')
                assert item['bal_qty'] == 8 and item['bal_val'] == 800,item
            results.append({'report':name,'passed':True,'columns':len(columns),'rows':len(rows),
              'summary':summary})
        except Exception as error:
            results.append({'report':name,'passed':False,'error':str(error),'trace':traceback.format_exc()})
finally:
    frappe.db.rollback()
    frappe.destroy()
(root/'financial-report-tests.json').write_text(json.dumps(results,indent=2,default=str))
print(json.dumps(results,indent=2,default=str))
raise SystemExit(0 if all(row['passed'] for row in results) else 1)
