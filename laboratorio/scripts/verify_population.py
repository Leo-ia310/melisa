"""Read-only reconciliation after natural naming and additional fixtures."""
from collections import Counter
from decimal import Decimal
from population_common import *

try:
    assert all(state['stages'].get(k) for k in ['names','human_resources','business','operations'])
    assert state.get('rename_financial_invariants_preserved')
    counts=Counter()
    for key,record in state['records'].items():
        doc=frappe.db.get_value(record['doctype'],record['name'],['docstatus'],as_dict=True)
        assert doc and doc.docstatus==(1 if record['submitted'] else 0), (key,record)
        counts[record['doctype']]+=1
    assert counts['Employee']==40 and counts['Salary Slip']==120 and counts['Attendance']==400
    labels={}
    for dt in ['Customer','Supplier','Item','Item Group','Price List','POS Profile','Mode of Payment','Contact']:
        labels[dt]=frappe.get_all(dt,filters={'name':['like','%DEMO%']},pluck='name',limit_page_length=0)
    assert not any(labels.values()), labels
    expected={f'ART-{i+301:05d}':Decimal(200) for i in range(150)}
    for i in range(200):
        for j in range(3):expected[f'ART-{(3*i+j)%150+301:05d}']-=Decimal(1+i%4)
    for code,qty in expected.items():
        actual=sum(Decimal(str(r.actual_qty)) for r in frappe.get_all('Bin',filters={'item_code':code},fields=['actual_qty']))
        assert actual==qty, (code,actual,qty)
    for i in range(200):
        row=state['records'][f'distribucion-{i+1:04d}']
        doc=frappe.db.get_value('Sales Invoice',row['name'],['grand_total','outstanding_amount'],as_dict=True)
        total=Decimal(str(doc.grand_total))
        due=total if i>=100 else total-(total/2).quantize(Decimal('.01')) if i%3==0 else Decimal(0)
        assert abs(Decimal(str(doc.outstanding_amount))-due)<Decimal('.011')
    for i in range(100):
        row=state['records'][f'abastecimiento-{i+1:04d}']
        doc=frappe.db.get_value('Purchase Invoice',row['name'],['grand_total','outstanding_amount'],as_dict=True)
        total=Decimal(str(doc.grand_total))
        due=total if i>=50 else total-(total/2).quantize(Decimal('.01')) if (i+100)%3==0 else Decimal(0)
        assert abs(Decimal(str(doc.outstanding_amount))-due)<Decimal('.011')
    for month in [9,10,11]:
        for i in range(40):
            doc=frappe.db.get_value('Salary Slip',state['records'][f'salary-slip-{month}-{i}']['name'],['gross_pay','net_pay'],as_dict=True)
            expected_pay=Decimal(14500+(i%12)*1750)
            assert abs(Decimal(str(doc.gross_pay))-expected_pay)<Decimal('.01')
            assert Decimal(str(doc.net_pay))>0
    unbalanced=frappe.db.sql('''SELECT voucher_type,voucher_no,SUM(debit-credit) FROM `tabGL Entry`
       WHERE company=%s AND is_cancelled=0 GROUP BY voucher_type,voucher_no HAVING ABS(SUM(debit-credit))>.005''',(COMPANY,))
    assert not unbalanced,unbalanced
    dangling={}
    for dt,field,target in [('Sales Invoice','customer','Customer'),('Purchase Invoice','supplier','Supplier'),('Sales Invoice Item','item_code','Item'),('Purchase Invoice Item','item_code','Item'),('Stock Ledger Entry','item_code','Item')]:
        dangling[f'{dt}.{field}']=frappe.db.sql(f'''SELECT COUNT(*) FROM `tab{dt}` d LEFT JOIN `tab{target}` m ON d.`{field}`=m.name WHERE COALESCE(d.`{field}`,'')!='' AND m.name IS NULL''')[0][0]
    assert not any(dangling.values()),dangling
    # Current stock includes the user's subsequent operations as well as fixtures.
    # The original v1 fixed quantities are historical, not today's balances.
    ledger=dict(frappe.db.sql('''SELECT item_code,SUM(actual_qty) FROM `tabStock Ledger Entry`
        WHERE company=%s AND is_cancelled=0 GROUP BY item_code''',(COMPANY,)))
    bins=dict(frappe.db.sql('''SELECT b.item_code,SUM(b.actual_qty) FROM `tabBin` b
        JOIN `tabWarehouse` w ON w.name=b.warehouse WHERE w.company=%s GROUP BY b.item_code''',(COMPANY,)))
    for code in set(ledger)|set(bins):
        assert abs(Decimal(str(ledger.get(code,0)))-Decimal(str(bins.get(code,0))))<Decimal('.001'), (code,ledger.get(code),bins.get(code))
    assert frappe.db.sql('PRAGMA integrity_check')[0][0]=='ok'
    totals={}
    for dt in ['Customer','Supplier','Item','Employee','Sales Invoice','Purchase Invoice','Payment Entry','Quotation','Sales Order','Purchase Order','Salary Slip','Attendance','Leave Allocation','Leave Application','Expense Claim','Journal Entry','Stock Entry','Contact','Address','Asset','Payroll Entry']:
        meta=frappe.get_meta(dt)
        filters={'company':COMPANY} if meta.has_field('company') else {}
        totals[dt]=frappe.db.count(dt,filters)
    result={'passed':True,'fictional':True,'company':COMPANY,'added_by_type':dict(counts),'current_totals':totals,'renamed':len(state['renames']),'stock_units_new_products':str(sum(expected.values())),'current_stock_items_reconciled':len(set(ledger)|set(bins)),'current_stock_units':str(sum(Decimal(str(qty)) for qty in bins.values())),'salary_slips_checked':120,'unbalanced_vouchers':len(unbalanced),'dangling_links':dangling,'sqlite_integrity':'ok','original_financial_invariants_preserved_during_rename':True}
    (ROOT/'population-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    state['verified']=True
    checkpoint()
    print(json.dumps(result,ensure_ascii=False,indent=2))
    frappe.destroy()
except Exception:
    fail('verification')
    raise
