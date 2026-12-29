"""Fictional bank, logistics, assets and commercial contact records."""
from population_common import *

try:
    assert state['stages'].get('business') and state['stages'].get('human_resources')
    company=frappe.get_doc('Company',COMPANY)
    masters=state['business_masters']
    source=masters['warehouse']
    warehouse_parent=frappe.db.get_value('Warehouse',{'company':COMPANY,'is_group':1},'name')
    destination=put('warehouse-branch','Warehouse',{'warehouse_name':'Bodega Granada','company':COMPANY,'parent_warehouse':warehouse_parent},filters={'company':COMPANY,'warehouse_name':'Bodega Granada'})
    bank=put('bank-master','Bank',{'bank_name':'Banco Horizonte'},filters={'name':'Banco Horizonte'})
    bank_account=company.default_bank_account
    cash=frappe.db.get_value('Account',{'company':COMPANY,'account_type':'Cash','is_group':0},'name')
    equity=frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Capital Stock'},'name')
    assert bank_account and cash and equity
    put('bank-operating-account','Bank Account',{'account_name':'Cuenta operativa','bank':bank,'is_company_account':1,'company':COMPANY,'account':bank_account,'is_default':1},filters={'company':COMPANY,'account_name':'Cuenta operativa'})
    put('initial-capital','Journal Entry',{'company':COMPANY,'posting_date':'2026-01-01','voucher_type':'Journal Entry','user_remark':'Aporte de capital para operaciones comerciales','accounts':[{'account':cash,'debit_in_account_currency':3000000},{'account':bank_account,'debit_in_account_currency':2000000},{'account':equity,'credit_in_account_currency':5000000}]},True,filters={'company':COMPANY,'user_remark':'Aporte de capital para operaciones comerciales'})
    for i in range(20):
        label=f'Traslado a caja operativa {i+1:02d}'
        put(f'bank-transfer-{i}','Journal Entry',{'company':COMPANY,'posting_date':f'2026-{i%10+2:02d}-15','voucher_type':'Bank Entry','user_remark':label,'cheque_no':f'TR-2026-{i+1:04d}','cheque_date':f'2026-{i%10+2:02d}-15','accounts':[{'account':cash,'debit_in_account_currency':2000+i*50},{'account':bank_account,'credit_in_account_currency':2000+i*50}]},True,filters={'company':COMPANY,'user_remark':label})
    for i in range(20):
        note=f'Traslado para abastecimiento de sucursal {i+1:02d}'
        put(f'stock-transfer-{i}','Stock Entry',{'company':COMPANY,'stock_entry_type':'Material Transfer','posting_date':f'2026-11-{i+1:02d}','set_posting_time':1,'from_warehouse':source,'to_warehouse':destination,'remarks':note,'items':[{'item_code':masters['new_items'][i],'qty':5,'s_warehouse':source,'t_warehouse':destination,'expense_account':company.default_expense_account,'cost_center':company.cost_center}]},True,filters={'company':COMPANY,'remarks':note})
    for i in range(70):
        dt='Customer' if i<50 else 'Supplier'
        party=(masters['customers'][i] if i<50 else masters['suppliers'][i-50])
        city=['Managua','Granada','León','Masaya','Estelí'][i%5]
        put(f'address-{i}','Address',{'address_title':party,'address_type':'Billing','address_line1':f'Avenida {PLACES[i%20]}, local {i+1}','city':city,'country':'Nicaragua','email_id':f'oficina{i+1}@comercios.example','links':[{'link_doctype':dt,'link_name':party}]},filters={'address_title':party,'address_type':'Billing'})
        fullname=person(600+i);first,last=fullname.split(' ',1)
        put(f'contact-{i}','Contact',{'first_name':first,'last_name':last,'email_ids':[{'email_id':f'contacto{i+1}@comercios.example','is_primary':1}],'links':[{'link_doctype':dt,'link_name':party}]},filters={'first_name':first,'last_name':last})
    for i in range(40):
        note=['Revisar disponibilidad del pedido','Confirmar fecha de despacho','Solicitar cotización al proveedor','Verificar saldo del cliente'][i%4]+f' · Gestión {i+1:02d}'
        put(f'followup-{i}','ToDo',{'allocated_to':'Administrator','description':note,'status':'Open','date':f'2026-12-{i%28+1:02d}','priority':['Low','Medium','High'][i%3]},filters={'description':note})
    # Draft receipts/deliveries show pending logistics without double-posting stock.
    for i in range(20):
        row={'item_code':masters['new_items'][i+20],'qty':10,'rate':65+i,'warehouse':source,'cost_center':company.cost_center,'expense_account':company.default_expense_account,'income_account':company.default_income_account}
        note=f'Programación de recepción {i+1:02d}'
        put(f'purchase-receipt-{i}','Purchase Receipt',{'company':COMPANY,'supplier':masters['suppliers'][i],'posting_date':f'2026-12-{i+1:02d}','set_posting_time':1,'currency':'NIO','conversion_rate':1,'buying_price_list':'Compra mayorista NIO','remarks':note,'items':[row]},filters={'company':COMPANY,'remarks':note})
        note=f'Programación de entrega {i+1:02d}'
        put(f'delivery-note-{i}','Delivery Note',{'company':COMPANY,'customer':masters['customers'][i],'posting_date':f'2026-12-{i+1:02d}','set_posting_time':1,'currency':'NIO','conversion_rate':1,'selling_price_list':'Venta al público NIO','price_list_currency':'NIO','plc_conversion_rate':1,'remarks':note,'items':[row]},filters={'company':COMPANY,'remarks':note})
    location=put('asset-location','Location',{'location_name':'Oficina central','is_group':0},filters={'name':'Oficina central'})
    fixed=frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Office Equipment'},'name')
    accumulated=frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Accumulated Depreciation'},'name')
    depreciation=frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Depreciation'},'name')
    assert fixed and accumulated and depreciation
    category=put('asset-category','Asset Category',{'asset_category_name':'Equipos y mobiliario de oficina','accounts':[{'company_name':COMPANY,'fixed_asset_account':fixed,'accumulated_depreciation_account':accumulated,'depreciation_expense_account':depreciation}]},filters={'name':'Equipos y mobiliario de oficina'})
    for i,title in enumerate(['Equipo de cómputo administrativo','Equipo de cómputo contable','Impresora de oficina','Escritorio ejecutivo','Archivador metálico']):
        code=f'AF-{i+1:04d}'
        put(f'asset-item-{i}','Item',{'item_code':code,'item_name':title,'stock_uom':'Unidad','item_group':'Suministros generales','is_stock_item':0,'is_fixed_asset':1,'asset_category':category},filters={'name':code})
        put(f'fixed-asset-{i}','Asset',{'company':COMPANY,'item_code':code,'asset_name':title,'location':location,'purchase_date':'2026-01-10','available_for_use_date':'2026-01-11','gross_purchase_amount':10000+i*2500,'net_purchase_amount':10000+i*2500,'asset_quantity':1,'is_existing_asset':1,'calculate_depreciation':0,'asset_category':category},filters={'company':COMPANY,'item_code':code,'asset_name':title})
    finish('operations')
except Exception:
    fail('operations')
    raise
